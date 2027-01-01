"""Every version's commands use the stored sign-in, print what the server sent and exit 1 on a failure."""

from __future__ import annotations

import importlib
import io
import json
import stat
import time
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

import httpx
import pytest
import respx
from dhis2w_core import cli_errors
from dhis2w_core.app_versions import newest_installable
from dhis2w_core.cli_output import JSON_OUTPUT
from dhis2w_core.profile import Profile, ProfilesFile, load_profiles_file, resolve, write_profiles_file
from dhis2w_core.rich_console import CliConsole
from dhis2w_core.token_store import token_store_for_scope
from pydantic import BaseModel
from rich.table import Table
from typer.testing import CliRunner

BASE = "https://dhis2.example"
TREES = ["v41", "v42", "v43", "v44"]
_SERVERS = {"v41": "2.41.4", "v42": "2.42.4", "v43": "2.43.1", "v44": "2.44-SNAPSHOT"}
_runner = CliRunner()


@pytest.fixture(params=TREES)
def tree(request: pytest.FixtureRequest) -> str:
    """One version tree."""
    return str(request.param)


@pytest.fixture(autouse=True)
def _environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """An empty working folder and configuration folder, with a raw environment profile."""
    for key in ("DHIS2_PROFILE", "DHIS2_USERNAME", "DHIS2_PASSWORD"):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("DHIS2_URL", BASE)
    monkeypatch.setenv("DHIS2_PAT", "token")
    monkeypatch.chdir(tmp_path)


def _plugin(tree: str, name: str, module: str = "cli") -> ModuleType:
    """Import one plugin module of a tree."""
    return importlib.import_module(f"dhis2w_core.{tree}.plugins.{name}.{module}")


def _connect(tree: str) -> None:
    """Answer the two requests every connection makes."""
    respx.get(f"{BASE}/").mock(return_value=httpx.Response(200, text=""))
    respx.get(f"{BASE}/api/system/info").mock(return_value=httpx.Response(200, json={"version": _SERVERS[tree]}))


def _oauth2(client_id: str = "cid") -> Profile:
    """An OAuth2 profile."""
    return Profile(
        base_url=BASE,
        auth="oauth2",
        client_id=client_id,
        client_secret="secret",
        scope="openid",
        redirect_uri="http://localhost:8765",
    )


def _token(tree: str, access: str) -> Any:
    """A token of the tree's own class, valid for an hour."""
    module = importlib.import_module(f"dhis2w_client.{tree}.auth.oauth2")
    return module.OAuth2Token(
        access_token=access, refresh_token="r", expires_at=time.time() + 3600, base_url=BASE, client_id="cid"
    )


async def _store(tree: str, scope: str, name: str, access: str) -> None:
    """Keep a token the way `profile login` does."""
    context = importlib.import_module(f"dhis2w_core.{tree}.client_context")
    token = _token(tree, access)
    store = token_store_for_scope(scope, token_type=type(token))
    await store.set(context.token_store_key(name, _oauth2()), token)
    await store.close()


@pytest.mark.parametrize("scope", ["global", "project"])
@respx.mock
async def test_a_command_uses_the_token_its_profile_signed_in_with(
    tree: str, scope: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Two profiles on one server and client are two people, and each keeps to its own token."""
    for key in ("DHIS2_URL", "DHIS2_PAT"):
        monkeypatch.delenv(key)
    folder = tmp_path / ".dhis2" if scope == "project" else tmp_path / "xdg" / "dhis2"
    people = ProfilesFile(default="alice", profiles={"alice": _oauth2(), "bob": _oauth2()})
    write_profiles_file(folder / "profiles.toml", people)
    await _store(tree, scope, "alice", "token-of-alice")
    await _store(tree, scope, "bob", "token-of-bob")
    _connect(tree)
    me = respx.get(f"{BASE}/api/me").mock(return_value=httpx.Response(200, json={"username": "x"}))
    for module in (f"dhis2w_core.{tree}.client_context", "dhis2w_core.client_context"):
        open_client = importlib.import_module(module).open_client
        for name, expected in ((None, "token-of-alice"), ("bob", "token-of-bob")):
            async with open_client(resolve(name).profile) as client:
                await client.get_raw("/api/me")
            assert me.calls.last.request.headers["Authorization"] == f"Bearer {expected}"


async def test_the_cached_sign_in_follows_a_renamed_profile_and_goes_with_a_removed_one(
    tree: str, tmp_path: Path
) -> None:
    """A removed profile leaves no usable token, and the default is not handed to another server."""
    path = tmp_path / "xdg" / "dhis2" / "profiles.toml"
    write_profiles_file(path, ProfilesFile(default="staging", profiles={"prod": _oauth2(), "staging": _oauth2()}))
    await _store(tree, "global", "staging", "token-of-staging")
    service = _plugin(tree, "profile", "service")
    context = importlib.import_module(f"dhis2w_core.{tree}.client_context")

    async def _kept(name: str) -> str | None:
        store = token_store_for_scope("global", token_type=type(_token(tree, "")))
        found = await store.get(context.token_store_key(name, _oauth2()))
        await store.close()
        return found.access_token if found else None

    service.rename_profile("staging", "trial")
    assert (await _kept("staging"), await _kept("trial")) == (None, "token-of-staging")
    service.remove_profile("trial")
    assert await _kept("trial") is None
    left = load_profiles_file(path)
    assert left.default is None
    assert list(left.profiles) == ["prod"]


def test_a_credential_is_never_on_disk_for_others_to_read(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The file is private from its first byte, a symlink stays one, and a failed write keeps the old file."""
    real = tmp_path / "dotfiles" / "profiles.toml"
    real.parent.mkdir()
    real.write_text("", encoding="utf-8")
    real.chmod(0o644)
    link = tmp_path / "profiles.toml"
    link.symlink_to(real)
    write_profiles_file(link, ProfilesFile(default="a", profiles={"a": _oauth2()}))
    assert link.is_symlink()
    assert stat.S_IMODE(real.stat().st_mode) == 0o600
    before = real.read_bytes()

    def _refuse(self: Path, target: Path) -> Path:
        raise OSError("disk full")

    monkeypatch.setattr(Path, "replace", _refuse)
    with pytest.raises(OSError, match="disk full"):
        write_profiles_file(link, ProfilesFile())
    assert real.read_bytes() == before
    assert [entry.name for entry in real.parent.iterdir()] == ["profiles.toml"]


@pytest.mark.parametrize(
    ("text", "shown"),
    [
        ("ANC visits [monthly]", "ANC visits [monthly]"),
        ("open [/done]", "open [/done]"),
        ("odd [/red]", "odd [/red]"),
        ("3 issue(s) [severity=CRITICAL]", "3 issue(s) [severity=CRITICAL]"),
        ("[bold red]failed[/bold red] [dim](abc)[/dim]", "failed (abc)"),
        ("[green]ok[/] [x]", "ok [x]"),
    ],
)
def test_a_name_with_brackets_is_printed_as_written(text: str, shown: str) -> None:
    """Only the CLI's own style tags are markup, in a line and in a table alike."""
    out = io.StringIO()
    console = CliConsole(file=out, width=200)
    table = Table()
    table.add_column("name")
    table.add_row(text)
    console.print(text)
    console.print(table)
    assert out.getvalue().startswith(shown + "\n")
    assert out.getvalue().count(shown) == 2


@respx.mock
def test_watching_a_failed_job_exits_1(tree: str) -> None:
    """A job that ends in an error is a failed command."""
    _connect(tree)
    row = {"uid": "n", "level": "ERROR", "completed": True, "message": "out of disk", "time": "2026-01-01T00:00:00.000"}
    respx.get(f"{BASE}/api/system/tasks/ANALYTICS_TABLE/job").mock(return_value=httpx.Response(200, json=[row]))
    result = _runner.invoke(_plugin(tree, "maintenance").app, ["task", "watch", "ANALYTICS_TABLE", "job"])
    assert result.exit_code == 1
    assert "failed" in result.output
    assert "done" not in result.output


@respx.mock
def test_json_output_covers_every_task_command(tree: str) -> None:
    """`--json` prints JSON, times included."""
    _connect(tree)
    row = {"uid": "n", "level": "INFO", "completed": True, "message": "ok", "time": "2026-01-01T00:00:00.000"}
    respx.get(f"{BASE}/api/system/tasks/ANALYTICS_TABLE/job").mock(return_value=httpx.Response(200, json=[row]))
    respx.get(f"{BASE}/api/system/tasks/ANALYTICS_TABLE").mock(return_value=httpx.Response(200, json={"job": [row]}))
    respx.get(f"{BASE}/api/system/tasks").mock(return_value=httpx.Response(200, json={"ANALYTICS_TABLE": {}}))
    app = _plugin(tree, "maintenance").app
    marker = JSON_OUTPUT.set(True)
    try:
        printed = [
            json.loads(_runner.invoke(app, arguments, catch_exceptions=False).stdout)
            for arguments in (
                ["task", "status", "ANALYTICS_TABLE", "job"],
                ["task", "list", "ANALYTICS_TABLE"],
                ["task", "types"],
            )
        ]
    finally:
        JSON_OUTPUT.reset(marker)
    assert printed[0][0]["time"].startswith("2026-01-01")
    assert printed[1:] == [["job"], ["ANALYTICS_TABLE"]]


class _HubVersion(BaseModel):
    """One published version of an app."""

    version: str | None
    channel: str | None = "stable"
    min_dhis2_version: str | None = None
    max_dhis2_version: str | None = None


def test_the_newest_version_is_one_this_dhis2_can_run() -> None:
    """A canary build and a version for a newer DHIS2 are left alone."""
    versions = [
        _HubVersion(version="1.9.0", min_dhis2_version="2.40"),
        _HubVersion(version="1.10.0", min_dhis2_version="2.40", max_dhis2_version="2.43"),
        _HubVersion(version="2.0.0", channel="canary", min_dhis2_version="2.40"),
        _HubVersion(version="3.0.0", min_dhis2_version="2.44"),
    ]

    def _pick(server: str | None) -> str | None:
        found = newest_installable(versions, server_version=server)
        return found.version if found else None

    assert [_pick(server) for server in ("2.43.1", "2.44-SNAPSHOT", "2.39.5")] == ["1.10.0", "3.0.0", None]


@pytest.mark.parametrize("as_json", [False, True])
@respx.mock
def test_an_app_that_could_not_be_updated_exits_1(tree: str, as_json: bool) -> None:
    """The table says FAILED and so does the exit code."""
    _connect(tree)
    respx.get(f"{BASE}/api/apps").mock(return_value=httpx.Response(200, json=[]))
    marker = JSON_OUTPUT.set(as_json)
    try:
        result = _runner.invoke(_plugin(tree, "apps").app, ["update", "nosuchapp"])
    finally:
        JSON_OUTPUT.reset(marker)
    assert result.exit_code == 1
    assert "FAILED" in result.output


@respx.mock
def test_every_attribute_filter_is_sent(tree: str) -> None:
    """Two filters narrow the list twice."""
    _connect(tree)
    route = respx.get(f"{BASE}/api/tracker/trackedEntities").mock(
        return_value=httpx.Response(200, json={"trackedEntities": []})
    )
    app = _plugin(tree, "tracker").app
    result = _runner.invoke(
        app, ["list", "--program", "prog", "--filter", "a:eq:x", "--filter", "b:eq:y"], catch_exceptions=False
    )
    assert result.exit_code == 0, result.output
    assert route.calls.last.request.url.params.get_list("filter") == ["a:eq:x", "b:eq:y"]


@respx.mock
def test_the_sample_value_is_never_written_over_a_real_one(tree: str) -> None:
    """A cell that holds a value is left as it is."""
    _connect(tree)
    respx.get(f"{BASE}/api/dataValueSets.json").mock(
        return_value=httpx.Response(200, json={"dataValues": [{"value": "17"}]})
    )
    written = respx.post(f"{BASE}/api/dataValueSets")
    result = _runner.invoke(_plugin(tree, "dev", "sample").app, ["data-value"])
    assert result.exit_code == 1
    assert "already holds a value" in result.output
    assert not written.called


@respx.mock
def test_an_exported_bundle_is_all_there_is_on_stdout(tree: str) -> None:
    """`d2w metadata export | jq` reads one JSON document, whatever the reference check found."""
    _connect(tree)
    element = {"id": "de", "name": "x", "categoryCombo": {"id": "elsewhere"}}
    respx.get(f"{BASE}/api/metadata").mock(return_value=httpx.Response(200, json={"dataElements": [element]}))
    result = _runner.invoke(_plugin(tree, "metadata").app, ["export", "--resource", "dataElements"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["dataElements"][0]["id"] == "de"
    assert "dangling" in result.stderr


@pytest.mark.parametrize("as_json", [False, True])
@respx.mock
def test_a_bulk_rename_that_was_refused_exits_1(tree: str, as_json: bool) -> None:
    """A script learns that nothing was written."""
    _connect(tree)
    rows = {"dataElements": [{"id": "de", "name": "a", "shortName": "a"}]}
    respx.get(f"{BASE}/api/dataElements").mock(return_value=httpx.Response(200, json=rows))
    respx.patch(f"{BASE}/api/dataElements/de").mock(return_value=httpx.Response(409, json={"message": "no"}))
    marker = JSON_OUTPUT.set(as_json)
    try:
        result = _runner.invoke(
            _plugin(tree, "metadata").app,
            ["rename", "dataElements", "--filter", "name:like:a", "--name-prefix", "X"],
        )
    finally:
        JSON_OUTPUT.reset(marker)
    assert result.exit_code == 1, result.output


@pytest.mark.parametrize("group", ["indicators", "program-indicators"])
@respx.mock
def test_an_expression_dhis2_refuses_exits_1(tree: str, group: str) -> None:
    """A check before creating something fails when the expression is wrong."""
    _connect(tree)
    respx.route(path__regex=r"/api/(indicators|programIndicators|expressions).*").mock(
        return_value=httpx.Response(200, json={"status": "ERROR", "message": "bad", "description": "Invalid"})
    )
    result = _runner.invoke(_plugin(tree, "metadata").app, [group, "validate-expression", "#{bad"])
    assert result.exit_code == 1, result.output


@respx.mock
def test_a_nested_field_is_one_column(tree: str) -> None:
    """`categoryCombo[id,name]` is a field and not two."""
    _connect(tree)
    row = {"id": "de", "categoryCombo": {"id": "cc", "name": "Sex"}}
    respx.get(f"{BASE}/api/dataElements").mock(return_value=httpx.Response(200, json={"dataElements": [row]}))
    result = _runner.invoke(
        _plugin(tree, "metadata").app, ["list", "dataElements", "--fields", "id,categoryCombo[id,name]"]
    )
    assert result.exit_code == 0, result.output
    assert "Sex" in result.output


def _raise_deliberate() -> None:
    raise ValueError("rename requires at least one of name / code")


def _raise_from_a_library() -> None:
    json.loads("{")


def _raise_key_error() -> None:
    raise KeyError("x")


def _raise_timeout() -> None:
    raise TimeoutError("no answer after 5s")


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        (_raise_deliberate, SystemExit),
        (_raise_timeout, SystemExit),
        (_raise_from_a_library, json.JSONDecodeError),
        (_raise_key_error, KeyError),
    ],
)
def test_a_mistake_is_one_line_and_a_defect_keeps_its_traceback(
    command: Callable[[], None], expected: type[BaseException], capsys: pytest.CaptureFixture[str]
) -> None:
    """What the project words for the user is printed, and anything else stays a report of a bug."""
    command.__globals__["__name__"] = "dhis2w_core.example"
    try:
        with pytest.raises(expected) as raised:
            cli_errors.run_app(command)  # type: ignore[arg-type]
    finally:
        command.__globals__["__name__"] = __name__
    if isinstance(raised.value, SystemExit):
        assert raised.value.code == 1
        assert capsys.readouterr().err.startswith("error: ")
