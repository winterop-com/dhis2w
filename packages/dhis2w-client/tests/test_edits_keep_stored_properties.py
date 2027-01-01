"""An edit writes back every property DHIS2 stores on the object — respx-mocked, across every version tree.

A `PUT` replaces the whole object, so a property missing from the body is reset on the server. The
mocked reads answer the way DHIS2 does: `fields=:owner` gives the whole object, and any narrower
selector gives only the identity, so a write built from a narrow read shows up as a lost property.
"""

from __future__ import annotations

import json
from collections.abc import AsyncGenerator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any

import httpx
import pytest
import respx
from dhis2w_client import BasicAuth, Dhis2Client, OptionSpec
from dhis2w_client._owned import content_of, overlay_changes
from dhis2w_client.v43 import CategoryOption, Program

_HOST = "https://dhis2.example"
_UID = "ObjectUid01"

#: Properties no accessor reads on its own, on every kind of object.
_KEPT: dict[str, Any] = {
    "sharing": {"public": "r-------", "users": {}, "userGroups": {}},
    "translations": [{"property": "NAME", "locale": "fr", "value": "Nom"}],
    "attributeValues": [{"value": "x", "attribute": {"id": "Attribute01"}}],
    "aPropertyOfALaterRelease": {"nested": [1, 2]},
}

Edit = Callable[[Dhis2Client], Awaitable[Any]]


def _rename(accessor: str) -> Edit:
    """Return an edit that renames the object through `client.<accessor>`."""
    return lambda client: getattr(client, accessor).rename(_UID, name="New name")


def _read_and_update(accessor: str) -> Edit:
    """Return an edit that reads the object and hands it straight back to `update`."""

    async def edit(client: Dhis2Client) -> None:
        bound = getattr(client, accessor)
        await bound.update(await bound.get(_UID))

    return edit


_RENAMED = {
    "programs": "programs",
    "program_stages": "programStages",
    "data_elements": "dataElements",
    "data_sets": "dataSets",
    "sections": "sections",
    "indicators": "indicators",
    "program_indicators": "programIndicators",
    "validation_rules": "validationRules",
    "predictors": "predictors",
    "organisation_unit_levels": "organisationUnitLevels",
    "categories": "categories",
    "category_options": "categoryOptions",
    "category_combos": "categoryCombos",
    "tracked_entity_types": "trackedEntityTypes",
    "tracked_entity_attributes": "trackedEntityAttributes",
}

_UPDATED = {
    **{accessor: path for accessor, path in _RENAMED.items() if accessor != "organisation_unit_levels"},
    "organisation_units": "organisationUnits",
    "data_element_groups": "dataElementGroups",
    "data_element_group_sets": "dataElementGroupSets",
    "indicator_groups": "indicatorGroups",
    "indicator_group_sets": "indicatorGroupSets",
    "organisation_unit_groups": "organisationUnitGroups",
    "organisation_unit_group_sets": "organisationUnitGroupSets",
    "category_option_groups": "categoryOptionGroups",
    "category_option_group_sets": "categoryOptionGroupSets",
    "program_indicator_groups": "programIndicatorGroups",
    "validation_rule_groups": "validationRuleGroups",
    "predictor_groups": "predictorGroups",
}

_LINKED: dict[str, tuple[str, Edit]] = {
    "programs.add_attribute": ("programs", lambda c: c.programs.add_attribute(_UID, "Linked00002")),
    "programs.remove_attribute": ("programs", lambda c: c.programs.remove_attribute(_UID, "Linked00001")),
    "program_stages.add_element": ("programStages", lambda c: c.program_stages.add_element(_UID, "Linked00002")),
    "program_stages.remove_element": ("programStages", lambda c: c.program_stages.remove_element(_UID, "Linked00001")),
    "program_stages.reorder": ("programStages", lambda c: c.program_stages.reorder(_UID, ["Linked00001"])),
    "data_sets.add_element": ("dataSets", lambda c: c.data_sets.add_element(_UID, "Linked00002")),
    "data_sets.remove_element": ("dataSets", lambda c: c.data_sets.remove_element(_UID, "Linked00001")),
    "sections.add_element": ("sections", lambda c: c.sections.add_element(_UID, "Linked00002")),
    "sections.remove_element": ("sections", lambda c: c.sections.remove_element(_UID, "Linked00001")),
    "sections.reorder": ("sections", lambda c: c.sections.reorder(_UID, ["Linked00001"])),
    "tracked_entity_types.add_attribute": (
        "trackedEntityTypes",
        lambda c: c.tracked_entity_types.add_attribute(_UID, "Linked00002"),
    ),
    "tracked_entity_types.remove_attribute": (
        "trackedEntityTypes",
        lambda c: c.tracked_entity_types.remove_attribute(_UID, "Linked00001"),
    ),
    "organisation_units.move": ("organisationUnits", lambda c: c.organisation_units.move(_UID, "NewParent01")),
    "data_elements.set_legend_sets": (
        "dataElements",
        lambda c: c.data_elements.set_legend_sets(_UID, legend_set_uids=["LegendSet01"]),
    ),
    "category_options.set_validity_window": (
        "categoryOptions",
        lambda c: c.category_options.set_validity_window(_UID, start_date="2024-01-01", end_date=None),
    ),
}

_EDITS: dict[str, tuple[str, Edit]] = {
    **{f"{accessor}.rename": (path, _rename(accessor)) for accessor, path in _RENAMED.items()},
    **{f"{accessor}.update": (path, _read_and_update(accessor)) for accessor, path in _UPDATED.items()},
    **_LINKED,
}

_LINK_ROW = {"id": "LinkRow0001", "renderType": {"MOBILE": {"type": "DEFAULT"}}, "sortOrder": 1}


def _stored(**properties: Any) -> dict[str, Any]:
    """Return an object as `fields=:owner` gives it, with a row in each link table the edits touch."""
    return {
        "id": _UID,
        "name": "Old name",
        **_KEPT,
        "programTrackedEntityAttributes": [{**_LINK_ROW, "trackedEntityAttribute": {"id": "Linked00001"}}],
        "trackedEntityTypeAttributes": [{**_LINK_ROW, "trackedEntityAttribute": {"id": "Linked00001"}}],
        "programStageDataElements": [{**_LINK_ROW, "dataElement": {"id": "Linked00001"}}],
        "dataSetElements": [{"dataElement": {"id": "Linked00001"}, "dataSet": {"id": _UID}}],
        "dataElements": [{"id": "Linked00001"}],
        **properties,
    }


def _serve(path: str, stored: dict[str, Any]) -> None:
    """Answer reads of one object: whole for `:owner`, and only its identity for any other selector."""

    def answer(request: httpx.Request) -> httpx.Response:
        whole = str(request.url.params.get("fields")).startswith(":owner")
        return httpx.Response(200, json=stored if whole else {"id": stored["id"], "name": stored["name"]})

    respx.get(f"{_HOST}/api/{path}/{stored['id']}").mock(side_effect=answer)


@asynccontextmanager
async def _connected() -> AsyncGenerator[Dhis2Client]:
    """Yield a connected client for the mocked server."""
    async with Dhis2Client(_HOST, auth=BasicAuth(username="admin", password="district")) as client:
        yield client


@pytest.mark.parametrize("edit_name", list(_EDITS))
@respx.mock
async def test_an_edit_sends_back_every_stored_property(
    edit_name: str, server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """Whatever the edit does not name reaches DHIS2 as it was stored."""
    mock_system_info(server_version)
    path, edit = _EDITS[edit_name]
    _serve(path, _stored())
    put = respx.put(f"{_HOST}/api/{path}/{_UID}").mock(return_value=httpx.Response(200, json={}))
    async with _connected() as client:
        await edit(client)
    body = json.loads(put.calls.last.request.content)
    assert {key: body.get(key) for key in _KEPT} == _KEPT
    if edit_name.endswith(".rename"):
        assert body["name"] == "New name"


@respx.mock
async def test_the_rows_an_edit_leaves_alone_keep_their_columns(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """Adding an attribute to a program leaves the identity and rendering of the other rows in place."""
    mock_system_info(server_version)
    _serve("programs", _stored())
    put = respx.put(f"{_HOST}/api/programs/{_UID}").mock(return_value=httpx.Response(200, json={}))
    async with _connected() as client:
        await client.programs.add_attribute(_UID, "Linked00002")
    rows = json.loads(put.calls.last.request.content)["programTrackedEntityAttributes"]
    assert rows[0] == {**_LINK_ROW, "trackedEntityAttribute": {"id": "Linked00001"}}
    assert rows[1]["trackedEntityAttribute"] == {"id": "Linked00002"}


@respx.mock
async def test_clearing_a_validity_bound_removes_it(server_version: str, mock_system_info: Callable[..., None]) -> None:
    """A bound given as `None` leaves the body, which is how a full write clears it."""
    mock_system_info(server_version)
    _serve("categoryOptions", _stored(startDate="2020-01-01T00:00:00.000", endDate="2021-01-01T00:00:00.000"))
    put = respx.put(f"{_HOST}/api/categoryOptions/{_UID}").mock(return_value=httpx.Response(200, json={}))
    async with _connected() as client:
        await client.category_options.set_validity_window(_UID, start_date="2024-01-01", end_date=None)
    body = json.loads(put.calls.last.request.content)
    assert body["startDate"].startswith("2024-01-01")
    assert "endDate" not in body


@pytest.mark.parametrize("operation", ["add", "remove"])
@respx.mock
async def test_changing_a_dashboard_item_keeps_the_dashboard_and_its_other_items(
    operation: str, server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """The filters, the sharing and an app item's key survive an item coming or going."""
    mock_system_info(server_version)
    app_item = {"id": "AppItem0001", "type": "APP", "appKey": "line-listing", "x": 0, "y": 0, "height": 20}
    chart_item = {"id": "Chart000001", "type": "VISUALIZATION", "visualization": {"id": "Viz00000001"}, "y": 20}
    _serve(
        "dashboards",
        _stored(restrictFilters=True, allowedFilters=["pe"], dashboardItems=[app_item, chart_item]),
    )
    imported = respx.post(f"{_HOST}/api/metadata").mock(return_value=httpx.Response(200, json={"status": "OK"}))
    async with _connected() as client:
        if operation == "add":
            await client.dashboards.add_item(_UID, "Viz00000002")
        else:
            await client.dashboards.remove_item(_UID, "Chart000001")
    dashboard = json.loads(imported.calls.last.request.content)["dashboards"][0]
    assert {key: dashboard.get(key) for key in _KEPT} == _KEPT
    assert dashboard["restrictFilters"] is True
    assert dashboard["allowedFilters"] == ["pe"]
    assert dashboard["dashboardItems"][0] == app_item
    assert len(dashboard["dashboardItems"]) == (3 if operation == "add" else 1)


def _serve_options(*options: dict[str, Any]) -> respx.Route:
    """Answer the option read with `options` and accept the import."""
    respx.get(f"{_HOST}/api/options").mock(return_value=httpx.Response(200, json={"options": list(options)}))
    return respx.post(f"{_HOST}/api/metadata").mock(return_value=httpx.Response(200, json={"status": "OK"}))


@respx.mock
async def test_a_partial_option_sync_leaves_positions_alone(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """An option named without a position keeps its own, and a new one goes after the last."""
    mock_system_info(server_version)
    imported = _serve_options(
        {"id": "OptionA0001", "code": "A", "name": "A", "sortOrder": 1},
        {"id": "OptionB0001", "code": "B", "name": "B", "sortOrder": 2},
        {"id": "OptionC0001", "code": "C", "name": "C", "sortOrder": 3},
    )
    async with _connected() as client:
        report = await client.option_sets.upsert_options(
            "OptionSet01",
            [OptionSpec(code="C", name="C"), OptionSpec(code="D", name="D"), OptionSpec(code="E", name="E")],
        )
    assert (report.skipped, report.updated, report.added) == (["C"], [], ["D", "E"])
    sent = json.loads(imported.calls.last.request.content)["options"]
    assert [(option["code"], option["sortOrder"]) for option in sent] == [("D", 4), ("E", 5)]


@respx.mock
async def test_a_renamed_option_keeps_everything_else(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """The import replaces the option, so the rename carries its description and style along."""
    mock_system_info(server_version)
    stored = {
        "id": "OptionA0001",
        "code": "A",
        "name": "A",
        "sortOrder": 1,
        "optionSet": {"id": "OptionSet01"},
        "description": "Kept",
        "style": {"color": "#ff0000"},
        **_KEPT,
    }
    imported = _serve_options(stored)
    async with _connected() as client:
        report = await client.option_sets.upsert_options("OptionSet01", [OptionSpec(code="A", name="Renamed")])
    assert report.updated == ["A"]
    assert json.loads(imported.calls.last.request.content)["options"] == [{**stored, "name": "Renamed"}]


@pytest.mark.parametrize("resource", ["visualizations", "maps", "legend_sets"])
@respx.mock
async def test_a_copy_carries_the_content_and_not_the_identity(
    resource: str, server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """A clone has every property that decides how the original looks, and none that only the original may hold."""
    mock_system_info(server_version)
    path = {"visualizations": "visualizations", "maps": "maps", "legend_sets": "legendSets"}[resource]
    layer = {
        "id": "Layer000001",
        "method": 3,
        "organisationUnits": [{"id": "OrgUnit0001"}],
        "columns": [{"id": "dx"}],
        "rows": [],
    }
    legend = {"id": "Legend00001", "name": "Low", "startValue": 0, "endValue": 5, "image": "low.png"}
    _serve(path, _stored(code="UNIQUE", title="Title", symbolizer="color", mapViews=[layer], legends=[legend]))

    def read_back(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"id": "CopyUid0001", "name": "Copy"})

    respx.get(f"{_HOST}/api/{path}/CopyUid0001").mock(side_effect=read_back)
    imported = respx.post(f"{_HOST}/api/metadata").mock(return_value=httpx.Response(200, json={"status": "OK"}))
    async with _connected() as client:
        await getattr(client, resource).clone(_UID, new_name="Copy", new_uid="CopyUid0001")
    copy = json.loads(imported.calls.last.request.content)[path][0]
    assert (copy["id"], copy["name"], copy["title"], copy["symbolizer"]) == ("CopyUid0001", "Copy", "Title", "color")
    assert not {"code", "sharing", "translations", "attributeValues"} & set(copy)
    if resource == "maps":
        assert copy["mapViews"] == [{"method": 3, "organisationUnits": [{"id": "OrgUnit0001"}]}]
    if resource == "legend_sets":
        assert copy["legends"][0]["image"] == "low.png"
        assert copy["legends"][0]["id"] != "Legend00001"


@respx.mock
async def test_copying_a_map_with_a_fixed_period_sends_the_axes_to_its_own_endpoint(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """A layer's fixed period is only stored from its axes, which the metadata import does not read whole."""
    mock_system_info(server_version)
    axis = {"dimension": "pe", "items": [{"id": "2025", "dimensionItemType": "PERIOD"}]}
    layer = {"id": "Layer000001", "periods": [{"id": "2025"}], "columns": [], "filters": [axis]}
    _serve("maps", _stored(mapViews=[layer]))
    respx.get(f"{_HOST}/api/maps/CopyUid0001").mock(
        return_value=httpx.Response(200, json={"id": "CopyUid0001", "name": "Copy"})
    )
    created = respx.post(f"{_HOST}/api/maps").mock(return_value=httpx.Response(201, json={"status": "OK"}))
    async with _connected() as client:
        await client.maps.clone(_UID, new_name="Copy", new_uid="CopyUid0001")
    sent = json.loads(created.calls.last.request.content)
    assert sent["id"] == "CopyUid0001"
    assert sent["mapViews"] == [{"periods": [{"id": "2025"}], "columns": [], "filters": [axis]}]


def test_overlay_removes_a_row_the_caller_left_out() -> None:
    """A list on the model is the whole list, and a row that stays keeps the columns the model does not state."""
    stored = _stored(
        programTrackedEntityAttributes=[
            {**_LINK_ROW, "trackedEntityAttribute": {"id": "Linked00001"}},
            {"id": "LinkRow0002", "trackedEntityAttribute": {"id": "Linked00002"}},
        ]
    )
    program = Program.model_validate(
        {
            "id": _UID,
            "programTrackedEntityAttributes": [{"trackedEntityAttribute": {"id": "Linked00001"}, "mandatory": True}],
        }
    )
    rows = overlay_changes(stored, program)["programTrackedEntityAttributes"]
    assert rows == [{**_LINK_ROW, "trackedEntityAttribute": {"id": "Linked00001"}, "mandatory": True}]


def test_overlay_tells_an_unset_field_from_a_cleared_one() -> None:
    """`None` set by the caller clears the property, and a field never set keeps the stored value."""
    option = CategoryOption(id=_UID)
    option.description = None
    body = overlay_changes({"id": _UID, "name": "Kept", "description": "Gone"}, option)
    assert body == {"id": _UID, "name": "Kept"}


def test_content_of_leaves_the_original_untouched() -> None:
    """Taking the content for a copy does not change the object it was read from."""
    owned = {"id": _UID, "code": "C", "name": "N"}
    assert content_of(owned) == {"name": "N"}
    assert owned == {"id": _UID, "code": "C", "name": "N"}
