"""A redirect is no answer, a paged answer is read to its end, and a partial failure names what failed."""

from __future__ import annotations

import importlib
import json
from collections.abc import AsyncIterator, Callable
from pathlib import Path
from typing import Any

import httpx
import httpx2
import pytest
import respx
from dhis2w_client import BasicAuth, Dhis2ApiError, Dhis2Client, Profile, is_valid_uid
from dhis2w_client.errors import OAuth2FlowError
from dhis2w_client.v43 import ReplaceOp
from pydantic import ValidationError

BASE = "https://dhis2.example"
TREES = ["v41", "v42", "v43", "v44"]


@pytest.fixture
async def client(server_version: str, mock_system_info: Callable[..., None]) -> AsyncIterator[Dhis2Client]:
    """A client connected to a mocked DHIS2 of each major."""
    with respx.mock:
        mock_system_info(server_version)
        async with Dhis2Client(BASE, auth=BasicAuth(username="a", password="b")) as connected:
            yield connected


async def test_a_write_answered_with_a_redirect_is_an_error(client: Dhis2Client) -> None:
    """A login redirect means the write was never handled, and its query can carry a token."""
    respx.post(f"{BASE}/api/tracker").mock(
        return_value=httpx.Response(302, headers={"Location": "/dhis-web-login/?ticket=secret"})
    )
    with pytest.raises(Dhis2ApiError, match="redirect to /dhis-web-login/") as raised:
        await client.tracker.add_event(program="p", program_stage="s", org_unit="o")
    assert raised.value.status_code == 302
    assert "secret" not in str(raised.value)


async def test_a_redirected_download_writes_no_file(client: Dhis2Client, tmp_path: Path) -> None:
    """A login page is not the export that was asked for."""
    respx.get(f"{BASE}/api/analytics.json").mock(
        return_value=httpx.Response(302, headers={"Location": "/login"}, text="<html>login</html>")
    )
    target = tmp_path / "analytics.json"
    with pytest.raises(Dhis2ApiError, match="redirect to /login"):
        await client.analytics.stream_to(target, params={"dimension": "dx:a"})
    assert not target.exists()


async def test_outstanding_reads_every_page_of_the_unit_asked_for(client: Dhis2Client) -> None:
    """DHIS2 drops `orgUnit` and `ouMode` on this endpoint, and answers with the whole program."""
    respx.get(f"{BASE}/api/programs/prog").mock(
        return_value=httpx.Response(200, json={"programStages": [{"id": "stage", "repeatable": False}]})
    )
    pages = {"1": ["e1", "e2"], "2": ["e3", "e4"], "3": ["e5"]}

    def _page(request: httpx.Request) -> httpx.Response:
        rows = pages[request.url.params["page"]]
        return httpx.Response(200, json={"enrollments": [{"enrollment": uid, "events": []} for uid in rows]})

    route = respx.get(f"{BASE}/api/tracker/enrollments").mock(side_effect=_page)
    found = await client.tracker.outstanding("prog", org_unit="unit", page_size=2)
    assert [row.enrollment for row in found] == ["e1", "e2", "e3", "e4", "e5"]
    sent = route.calls[0].request.url.params
    assert (sent["orgUnits"], sent["orgUnitMode"]) == ("unit", "DESCENDANTS")
    assert "orgUnit" not in sent
    assert "ouMode" not in sent


async def test_a_sql_view_gets_every_variable_and_answers_every_row(client: Dhis2Client) -> None:
    """Each variable and criterion is its own parameter, and the data endpoint pages at 50 unless told not to."""
    route = respx.get(f"{BASE}/api/sqlViews/view/data").mock(
        return_value=httpx.Response(200, json={"listGrid": {"headers": [], "rows": []}})
    )
    await client.sql_views.execute("view", variables={"a": "1", "b": "2"}, criteria={"x": "3", "y": "4"})
    sent = route.calls[0].request.url.params
    assert sent.get_list("var") == ["a:1", "b:2"]
    assert sent.get_list("criteria") == ["x:3", "y:4"]
    assert sent["paging"] == "false"


async def test_an_adhoc_sql_view_takes_variables_of_any_name(client: Dhis2Client) -> None:
    """A placeholder called `name` or `keep` is a placeholder, and never an option of the method."""
    view = {"id": "view", "name": "n", "type": "QUERY", "sqlQuery": "select 1"}
    respx.post(f"{BASE}/api/sqlViews").mock(return_value=httpx.Response(201, json={"status": "OK"}))
    respx.get(url__regex=rf"{BASE}/api/sqlViews/[^/]+$").mock(return_value=httpx.Response(200, json=view))
    data = respx.get(f"{BASE}/api/sqlViews/view/data").mock(
        return_value=httpx.Response(200, json={"listGrid": {"headers": [], "rows": []}})
    )
    removed = respx.delete(f"{BASE}/api/sqlViews/view").mock(return_value=httpx.Response(200, json={"status": "OK"}))
    await client.sql_views.runner.adhoc("n", "select 1", variables={"name": "abc", "keep": "x"}, other="y")
    assert data.calls[0].request.url.params.get_list("var") == ["name:abc", "keep:x", "other:y"]
    assert removed.called


async def test_validation_results_are_read_whole_unless_a_page_is_asked_for(client: Dhis2Client) -> None:
    """`/api/validationResults` pages at 50 on its own."""
    route = respx.get(f"{BASE}/api/validationResults").mock(
        return_value=httpx.Response(200, json={"validationResults": []})
    )
    await client.validation.list_results()
    await client.validation.list_results(page=2, page_size=10)
    assert route.calls[0].request.url.params["paging"] == "false"
    assert "paging" not in route.calls[1].request.url.params


async def test_a_grouped_import_sends_every_value_and_goes_on_after_a_refusal(client: Dhis2Client) -> None:
    """A value whose data element is in no data set is sent too, and each chunk's answer is returned."""
    respx.get(f"{BASE}/api/dataSets").mock(
        return_value=httpx.Response(
            200,
            json={
                "dataSets": [
                    {"id": "setA", "dataSetElements": [{"dataElement": {"id": "deA"}}]},
                    {"id": "setB", "dataSetElements": [{"dataElement": {"id": "deB"}}]},
                ]
            },
        )
    )
    bodies: list[dict[str, Any]] = []

    def _import(request: httpx.Request) -> httpx.Response:
        bodies.append(json.loads(request.content))
        if bodies[-1].get("dataSet") == "setA":
            conflict = {"object": "deA", "value": "not a number", "errorCode": "E7619"}
            return httpx.Response(
                409,
                json={
                    "status": "WARNING",
                    "response": {"importCount": {"imported": 0, "ignored": 1}, "conflicts": [conflict]},
                },
            )
        return httpx.Response(200, json={"status": "OK", "response": {"importCount": {"imported": 1}}})

    respx.post(f"{BASE}/api/dataValueSets").mock(side_effect=_import)
    version = client.version_key
    data_value = importlib.import_module(f"dhis2w_client.generated.{version}.oas").DataValue
    values = [data_value(dataElement=uid, period="202401", orgUnit="o", value="1") for uid in ("deA", "deX", "deB")]
    answers = await client.data_values.import_grouped_by_dataset(values)
    assert [body.get("dataSet") for body in bodies] == ["setA", None, "setB"]
    assert [str(answer.status) for answer in answers] == ["WARNING", "OK", "OK"]
    assert answers[0].conflict_rows()[0].error_code == "E7619"


async def test_a_bulk_patch_reports_a_lost_connection_beside_what_was_applied(client: Dhis2Client) -> None:
    """A 401 or a dropped connection on one object leaves the record of the others intact."""
    respx.patch(f"{BASE}/api/dataElements/ok").mock(return_value=httpx.Response(200, json={"status": "OK"}))
    respx.patch(f"{BASE}/api/dataElements/denied").mock(return_value=httpx.Response(401))
    respx.patch(f"{BASE}/api/dataElements/lost").mock(side_effect=httpx2.ReadTimeout("no answer"))
    operations = [ReplaceOp(path="/description", value=None)]
    result = await client.metadata.patch_bulk("dataElements", [(uid, operations) for uid in ("ok", "denied", "lost")])
    assert result.successful_uids == ["ok"]
    assert {failure.uid: failure.status_code for failure in result.failures} == {"denied": 401, "lost": None}


async def test_bulk_sharing_reports_a_lost_connection_beside_what_was_applied(client: Dhis2Client) -> None:
    """Sharing keeps the same record as patching does."""
    answers = {"ok": httpx.Response(200, json={"status": "OK"}), "denied": httpx.Response(401)}

    def _share(request: httpx.Request) -> httpx.Response:
        return answers[request.url.params["id"]]

    respx.post(f"{BASE}/api/sharing").mock(side_effect=_share)
    sharing = importlib.import_module(f"dhis2w_client.generated.{client.version_key}.oas").SharingObject()
    result = await client.metadata.apply_sharing_bulk("dataSet", ["ok", "denied"], sharing)
    assert result.successful_uids == ["ok"]
    assert [failure.status_code for failure in result.failures] == [401]


async def test_a_patch_that_clears_a_value_says_null(client: Dhis2Client) -> None:
    """`replace` without a `value` is no valid operation, so a None is written out."""
    route = respx.patch(f"{BASE}/api/dataElements/de").mock(return_value=httpx.Response(200, json={"status": "OK"}))
    await client.metadata.patch_bulk("dataElements", [("de", [ReplaceOp(path="/description", value=None)])])
    assert json.loads(route.calls[0].request.content) == [{"op": "replace", "path": "/description", "value": None}]


@pytest.mark.parametrize("tree", TREES)
def test_usage_looks_at_both_halves_of_an_expression(tree: str) -> None:
    """A data element used only in a denominator or a right side is still in use."""
    patterns = importlib.import_module(f"dhis2w_client.{tree}.metadata")._USAGE_PATTERNS["dataElements"]
    assert ("indicators", "denominator:ilike:{uid}") in patterns
    assert ("validationRules", "rightSide.expression:ilike:{uid}") in patterns


@pytest.mark.parametrize("tree", TREES)
@pytest.mark.parametrize(
    "answer",
    [
        httpx2.Response(307, headers={"Location": "https://other.example/oauth2/token"}),
        httpx2.Response(200, text="<html>login</html>"),
        httpx2.Response(200, json={"error": "nope"}),
        httpx2.Response(503, text="down"),
    ],
    ids=["redirect", "login-page", "no-token", "outage"],
)
async def test_the_token_endpoint_has_to_answer_with_a_token(
    tree: str, answer: httpx2.Response, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The client secret is sent to the configured server only, and any other answer is a sign-in failure."""
    module = importlib.import_module(f"dhis2w_client.{tree}.auth.oauth2")
    asked: list[str] = []

    def _handle(request: httpx2.Request) -> httpx2.Response:
        asked.append(str(request.url.host))
        return answer

    real = httpx2.AsyncClient
    monkeypatch.setattr(
        module.httpx2, "AsyncClient", lambda **options: real(transport=httpx2.MockTransport(_handle), **options)
    )

    class _Store:
        async def get(self, key: str) -> None:
            return None

        async def set(self, key: str, token: object) -> None:
            return None

    provider = module.OAuth2Auth(
        base_url=BASE,
        client_id="cid",
        client_secret="shh",
        scope="ALL",
        redirect_uri="http://127.0.0.1:1",
        token_store=_Store(),
    )
    with pytest.raises(OAuth2FlowError) as raised:
        await provider._exchange_code("code", "verifier")
    expired = module.OAuth2Token(access_token="a", refresh_token="r", expires_at=0)
    with pytest.raises(OAuth2FlowError):
        await provider._refresh(expired)
    assert set(asked) == {"dhis2.example"}
    assert "shh" not in str(raised.value)


def test_a_refused_credential_is_not_repeated_in_the_error() -> None:
    """A cookie with a line break in it is refused without printing it."""
    cookie = "JSESSIONID=0123456789ABCDEF;\nXSRF-TOKEN=tok"
    with pytest.raises(ValidationError) as raised:
        Profile(base_url=BASE, auth="session", cookie=cookie)
    assert "0123456789" not in str(raised.value)


@pytest.mark.parametrize("tree", TREES)
@pytest.mark.parametrize(("is_dhis2", "expected"), [(True, f"{BASE}/apps/dhis2"), (False, BASE)])
@respx.mock
async def test_a_path_that_reads_like_an_app_is_kept_when_dhis2_answers_there(
    tree: str, is_dhis2: bool, expected: str
) -> None:
    """`/apps/dhis2` can be where DHIS2 is served, and `/apps/dashboard` an address copied from the browser."""
    respx.get(f"{BASE}/apps/dhis2/").mock(return_value=httpx.Response(200, text="ok"))
    respx.get(f"{BASE}/apps/dhis2/api/system/info").mock(
        return_value=httpx.Response(200, json={"version": "2.43.1", "contextPath": BASE})
        if is_dhis2
        else httpx.Response(404)
    )
    module = importlib.import_module(f"dhis2w_client.{tree}.client")
    resolve = module.Dhis2Client._resolve_canonical_base_url
    assert await resolve(f"{BASE}/apps/dhis2/") == expected


@pytest.mark.parametrize("tree", TREES)
def test_a_legend_set_spec_gives_its_legends_the_same_uids_on_every_run(tree: str) -> None:
    """A second run updates the legends of the set, and another set has legends of its own."""
    module = importlib.import_module(f"dhis2w_client.{tree}.legend_sets")
    legends = [module.LegendSpec(start=start, end=start + 10, color="#ff0000") for start in range(0, 50, 10)]

    def _uids(set_uid: str) -> list[str]:
        built = module.LegendSetSpec(uid=set_uid, name="Coverage", legends=legends).build()
        return [legend["id"] for legend in built.model_dump(mode="json")["legends"]]

    first = _uids("LsCoverage1")
    assert first == _uids("LsCoverage1")
    assert len(set(first) | set(_uids("LsCoverage2"))) == 10
    assert all(is_valid_uid(uid) for uid in first)


@pytest.mark.parametrize("tree", TREES)
def test_a_collection_is_named_as_dhis2_names_it(tree: str) -> None:
    """`children` is read into a field, and a typed series reaches the server under `series`."""
    schemas = f"dhis2w_client.generated.{tree}.schemas"
    unit_class = importlib.import_module(f"{schemas}.organisation_unit").OrganisationUnit
    unit = unit_class.model_validate({"children": [{"id": "c"}], "ancestors": [{"id": "a"}], "users": [{"id": "u"}]})
    assert [unit.children[0]["id"], unit.ancestors[0]["id"], unit.users[0]["id"]] == ["c", "a", "u"]
    visualization_class = importlib.import_module(f"{schemas}.visualization").Visualization
    fields = set(visualization_class.model_fields)
    assert {"series", "sorting", "optionalAxes"} <= fields
    assert not {"seriesItems", "sortingItems"} & fields
