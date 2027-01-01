"""Tests for `TaskModule.await_completion` + `iter_notifications` + `parse_task_ref`."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import httpx
import pytest
import respx
from dhis2w_client import BasicAuth, Dhis2Client, TaskTimeoutError, parse_task_ref
from dhis2w_client.v43.tasks import TaskCompletion


def test_parse_task_ref_tuple_passthrough() -> None:
    """Tuples return unchanged."""
    assert parse_task_ref(("ANALYTICS_TABLE", "xYz")) == ("ANALYTICS_TABLE", "xYz")


def test_parse_task_ref_string_splits_on_last_slash() -> None:
    """`JOB_TYPE/uid` strings split into a tuple."""
    assert parse_task_ref("METADATA_IMPORT/abc123") == ("METADATA_IMPORT", "abc123")
    # Extra slashes in a hypothetical jobType survive via rpartition.
    assert parse_task_ref("FOO/BAR/xyz") == ("FOO/BAR", "xyz")


def test_parse_task_ref_rejects_malformed() -> None:
    """Strings without a slash or empty halves are rejected."""
    with pytest.raises(ValueError, match="JOB_TYPE"):
        parse_task_ref("nosep")
    with pytest.raises(ValueError, match="JOB_TYPE"):
        parse_task_ref("/xyz")


def _mock_connect_preamble() -> None:
    """Stub the canonical-URL + /api/system/info probes `Dhis2Client.connect()` performs."""
    respx.get("https://dhis2.example/").mock(return_value=httpx.Response(200, text="ok"))
    respx.get("https://dhis2.example/api/system/info").mock(
        return_value=httpx.Response(200, json={"version": "2.43.1"}),
    )


def _notifications(entries: list[dict[str, Any]]) -> httpx.Response:
    """Build a `/api/system/tasks/...` response. DHIS2 returns newest-first."""
    return httpx.Response(200, json=list(reversed(entries)))


@respx.mock
async def test_await_completion_returns_final_notification(monkeypatch: pytest.MonkeyPatch) -> None:
    """First poll: two in-progress rows; second poll adds a completed row. Helper returns TaskCompletion."""

    async def _instant_sleep(_: float) -> None:
        return None

    monkeypatch.setattr("dhis2w_client.v43.tasks.asyncio.sleep", _instant_sleep)
    _mock_connect_preamble()

    route = respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/uid123").mock(
        side_effect=[
            _notifications(
                [
                    {
                        "uid": "n1",
                        "time": "2026-04-20T12:00:01",
                        "level": "INFO",
                        "message": "starting",
                        "completed": False,
                    },
                    {
                        "uid": "n2",
                        "time": "2026-04-20T12:00:02",
                        "level": "INFO",
                        "message": "halfway",
                        "completed": False,
                    },
                ]
            ),
            _notifications(
                [
                    {
                        "uid": "n1",
                        "time": "2026-04-20T12:00:01",
                        "level": "INFO",
                        "message": "starting",
                        "completed": False,
                    },
                    {
                        "uid": "n2",
                        "time": "2026-04-20T12:00:02",
                        "level": "INFO",
                        "message": "halfway",
                        "completed": False,
                    },
                    {
                        "uid": "n3",
                        "time": "2026-04-20T12:00:03",
                        "level": "INFO",
                        "message": "all done",
                        "completed": True,
                    },
                ]
            ),
        ]
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        completion = await client.tasks.await_completion(
            ("ANALYTICS_TABLE", "uid123"),
            poll_interval=0.0,
        )
    finally:
        await client.close()

    assert isinstance(completion, TaskCompletion)
    assert completion.job_type == "ANALYTICS_TABLE"
    assert completion.task_uid == "uid123"
    assert [n.uid for n in completion.notifications] == ["n1", "n2", "n3"]
    assert completion.final.completed is True
    assert completion.message == "all done"
    assert completion.level == "INFO"
    assert route.call_count == 2  # one in-progress poll, one that saw the completion


@respx.mock
async def test_await_completion_dedupes_notifications_across_polls(monkeypatch: pytest.MonkeyPatch) -> None:
    """The same notification UIDs showing up in every poll aren't yielded twice."""

    async def _instant_sleep(_: float) -> None:
        return None

    monkeypatch.setattr("dhis2w_client.v43.tasks.asyncio.sleep", _instant_sleep)
    _mock_connect_preamble()

    respx.get("https://dhis2.example/api/system/tasks/METADATA_IMPORT/xyz").mock(
        side_effect=[
            _notifications([{"uid": "n1", "level": "INFO", "message": "one", "completed": False}]),
            _notifications(
                [
                    {"uid": "n1", "level": "INFO", "message": "one", "completed": False},
                    {"uid": "n2", "level": "INFO", "message": "two", "completed": True},
                ]
            ),
        ]
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        completion = await client.tasks.await_completion("METADATA_IMPORT/xyz", poll_interval=0.0)
    finally:
        await client.close()

    # n1 appeared in both poll results but was only yielded once.
    assert [n.uid for n in completion.notifications] == ["n1", "n2"]


@respx.mock
async def test_await_completion_times_out(monkeypatch: pytest.MonkeyPatch) -> None:
    """When no completion arrives before `timeout`, raises `TaskTimeoutError`."""

    async def _instant_sleep(_: float) -> None:
        return None

    # Advance a monotonic clock so the deadline check actually fires.
    now = [0.0]

    def fake_time() -> float:
        now[0] += 0.5
        return now[0]

    class _FakeLoop:
        def time(self) -> float:
            return fake_time()

    monkeypatch.setattr("dhis2w_client.v43.tasks.asyncio.sleep", _instant_sleep)
    monkeypatch.setattr("dhis2w_client.v43.tasks.asyncio.get_event_loop", lambda: _FakeLoop())
    _mock_connect_preamble()

    respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/stuck").mock(
        return_value=_notifications([{"uid": "n1", "level": "INFO", "message": "running", "completed": False}]),
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        with pytest.raises(TaskTimeoutError, match="ANALYTICS_TABLE/stuck"):
            await client.tasks.await_completion(
                ("ANALYTICS_TABLE", "stuck"),
                timeout=1.0,
                poll_interval=0.0,
            )
    finally:
        await client.close()


@respx.mock
async def test_iter_notifications_yields_chronologically(monkeypatch: pytest.MonkeyPatch) -> None:
    """Raw iterator path — yields DHIS2's entries oldest-first and stops on completed."""

    async def _instant_sleep(_: float) -> None:
        return None

    monkeypatch.setattr("dhis2w_client.v43.tasks.asyncio.sleep", _instant_sleep)
    _mock_connect_preamble()

    respx.get("https://dhis2.example/api/system/tasks/FOO/bar").mock(
        return_value=_notifications(
            [
                {"uid": "old", "level": "INFO", "message": "earliest", "completed": False},
                {"uid": "mid", "level": "INFO", "message": "middle", "completed": False},
                {"uid": "new", "level": "INFO", "message": "done", "completed": True},
            ]
        ),
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        yielded: list[str] = []
        async for n in client.tasks.iter_notifications("FOO/bar", poll_interval=0.0):
            yielded.append(n.uid or "")
    finally:
        await client.close()

    assert yielded == ["old", "mid", "new"]  # chronological, stopped on completed=True


@respx.mock
async def test_await_completion_unwraps_get_raw_data_wrapper(monkeypatch: pytest.MonkeyPatch) -> None:
    """`get_raw` wraps top-level JSON arrays under `{"data": [...]}`; the awaiter must unwrap."""

    async def _instant_sleep(_: float) -> None:
        return None

    monkeypatch.setattr("dhis2w_client.v43.tasks.asyncio.sleep", _instant_sleep)
    _mock_connect_preamble()

    # DHIS2 returns a bare array at this endpoint — `_parse_json` will wrap it.
    respx.get("https://dhis2.example/api/system/tasks/FOO/unwrap").mock(
        return_value=httpx.Response(
            200,
            json=[{"uid": "only", "level": "INFO", "message": "done", "completed": True}],
        )
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        completion = await client.tasks.await_completion("FOO/unwrap", poll_interval=0.0)
    finally:
        await client.close()

    assert completion.final.uid == "only"
    assert completion.final.message == "done"


@respx.mock
async def test_poll_once_returns_only_rows_new_since_cursor(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """A second `poll_once`, passed the first poll's cursor, returns only rows added since."""
    mock_system_info(server_version)
    respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/uid1").mock(
        side_effect=[
            _notifications(
                [
                    {"uid": "n1", "level": "INFO", "message": "one", "completed": False},
                    {"uid": "n2", "level": "INFO", "message": "two", "completed": False},
                ]
            ),
            _notifications(
                [
                    {"uid": "n1", "level": "INFO", "message": "one", "completed": False},
                    {"uid": "n2", "level": "INFO", "message": "two", "completed": False},
                    {"uid": "n3", "level": "INFO", "message": "three", "completed": False},
                ]
            ),
        ]
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        first = await client.tasks.poll_once(("ANALYTICS_TABLE", "uid1"))
        second = await client.tasks.poll_once(("ANALYTICS_TABLE", "uid1"), cursor=first.cursor)
    finally:
        await client.close()

    assert [n.uid for n in first.new] == ["n1", "n2"]  # chronological, oldest-first
    assert first.completed is False
    assert first.cursor == frozenset({"n1", "n2"})
    assert [n.uid for n in second.new] == ["n3"]  # only the newly-arrived row
    assert second.completed is False
    assert second.cursor == frozenset({"n1", "n2", "n3"})
    assert second.relative_notifier_endpoint == "/api/system/tasks/ANALYTICS_TABLE/uid1"


@respx.mock
async def test_poll_once_detects_completion_and_truncates(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """A `completed=True` row sets `completed` and ends `new` — a single poll sees the terminal row."""
    mock_system_info(server_version)
    respx.get("https://dhis2.example/api/system/tasks/METADATA_IMPORT/done").mock(
        return_value=_notifications(
            [
                {"uid": "a", "level": "INFO", "message": "start", "completed": False},
                {"uid": "b", "level": "INFO", "message": "finished", "completed": True},
            ]
        ),
    )

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        poll = await client.tasks.poll_once("METADATA_IMPORT/done")
    finally:
        await client.close()

    assert poll.completed is True
    assert [n.uid for n in poll.new] == ["a", "b"]
    assert poll.new[-1].completed is True


@respx.mock
async def test_poll_once_empty_feed_returns_nothing(server_version: str, mock_system_info: Callable[..., None]) -> None:
    """An empty notification feed yields no rows, no completion, and an empty cursor."""
    mock_system_info(server_version)
    respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/fresh").mock(
        return_value=httpx.Response(200, json=[]),
    )
    respx.get("https://dhis2.example/api/jobConfigurations/fresh").mock(return_value=httpx.Response(404, json={}))

    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        poll = await client.tasks.poll_once(("ANALYTICS_TABLE", "fresh"))
    finally:
        await client.close()

    assert poll.new == []
    assert poll.completed is False
    assert poll.cursor == frozenset()


@respx.mock
async def test_await_completion_reads_the_job_configuration_when_the_feed_is_cleared(
    monkeypatch: pytest.MonkeyPatch,
    server_version: str,
) -> None:
    """A feed that empties after rows ends the watch from `lastExecutedStatus` (DHIS2_ISSUES.md #143), on every tree."""

    async def _instant_sleep(_: float) -> None:
        return None

    monkeypatch.setattr("asyncio.sleep", _instant_sleep)
    respx.get("https://dhis2.example/").mock(return_value=httpx.Response(200, text="ok"))
    respx.get("https://dhis2.example/api/system/info").mock(
        return_value=httpx.Response(200, json={"version": server_version}),
    )
    respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/uid123").mock(
        side_effect=[
            _notifications([{"uid": "n1", "message": "Generating resource tables", "completed": False}]),
            _notifications([]),
        ],
    )
    configuration = respx.get("https://dhis2.example/api/jobConfigurations/uid123").mock(
        return_value=httpx.Response(
            200,
            json={"jobStatus": "DISABLED", "lastExecutedStatus": "FAILED", "lastExecuted": "2026-10-01T05:30:51.000"},
        ),
    )

    async with Dhis2Client("https://dhis2.example", auth=BasicAuth(username="admin", password="district")) as client:
        completion = await client.tasks.await_completion(("ANALYTICS_TABLE", "uid123"), timeout=30)

    assert configuration.called
    assert completion.final.completed is True
    assert completion.level == "ERROR"
    assert "failed" in completion.message


@respx.mock
@pytest.mark.parametrize(
    "configuration",
    [
        httpx.Response(200, json={"jobStatus": "SCHEDULED", "lastExecutedStatus": "NOT_STARTED"}),
        httpx.Response(
            200, json={"jobStatus": "SCHEDULED", "lastExecutedStatus": "COMPLETED", "schedulingType": "CRON"}
        ),
        httpx.Response(404, json={"message": "no such job"}),
    ],
    ids=["not-started", "the-run-before", "no-configuration"],
)
async def test_an_empty_feed_before_any_row_keeps_waiting(
    monkeypatch: pytest.MonkeyPatch, configuration: httpx.Response
) -> None:
    """An empty feed on the first polls is a job that has not started, unless its configuration says it ended."""

    async def _instant_sleep(_: float) -> None:
        return None

    monkeypatch.setattr("asyncio.sleep", _instant_sleep)
    _mock_connect_preamble()
    respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/uid123").mock(
        side_effect=[
            _notifications([]),
            _notifications([{"uid": "n1", "message": "done", "completed": True}]),
        ],
    )
    respx.get("https://dhis2.example/api/jobConfigurations/uid123").mock(return_value=configuration)

    async with Dhis2Client("https://dhis2.example", auth=BasicAuth(username="admin", password="district")) as client:
        completion = await client.tasks.await_completion(("ANALYTICS_TABLE", "uid123"), timeout=30)

    assert completion.message == "done"


@respx.mock
async def test_a_job_that_fails_before_the_first_poll_is_reported(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """A job that runs once and wiped its feed already has its outcome in the job configuration."""
    mock_system_info(server_version)
    respx.get("https://dhis2.example/api/system/tasks/ANALYTICS_TABLE/uid123").mock(return_value=_notifications([]))
    respx.get("https://dhis2.example/api/jobConfigurations/uid123").mock(
        return_value=httpx.Response(
            200, json={"jobStatus": "DISABLED", "lastExecutedStatus": "FAILED", "schedulingType": "ONCE_ASAP"}
        )
    )

    async with Dhis2Client("https://dhis2.example", auth=BasicAuth(username="admin", password="district")) as client:
        completion = await client.tasks.await_completion(("ANALYTICS_TABLE", "uid123"), timeout=30)

    assert completion.level == "ERROR"


@respx.mock
async def test_running_lists_the_job_configurations_running_now(
    server_version: str, mock_system_info: Callable[..., None]
) -> None:
    """`tasks.running` asks for one type's RUNNING job configurations and types each one."""
    mock_system_info(server_version)
    route = respx.get("https://dhis2.example/api/jobConfigurations").mock(
        return_value=httpx.Response(
            200,
            json={
                "jobConfigurations": [
                    {
                        "id": "fPcZAVZHbf7",
                        "name": "ANALYTICS_TABLE (1792660177041)",
                        "jobType": "ANALYTICS_TABLE",
                        "jobStatus": "RUNNING",
                        "schedulingType": "ONCE_ASAP",
                    }
                ]
            },
        )
    )
    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        running = await client.tasks.running("ANALYTICS_TABLE")
    finally:
        await client.close()
    assert [(job.id, str(job.jobStatus)) for job in running] == [("fPcZAVZHbf7", "RUNNING")]
    params = route.calls.last.request.url.params
    assert params.get_list("filter") == ["jobType:eq:ANALYTICS_TABLE", "jobStatus:eq:RUNNING"]
    assert params["paging"] == "false"


@respx.mock
async def test_running_is_empty_when_nothing_runs(server_version: str, mock_system_info: Callable[..., None]) -> None:
    """No running job of the type is an empty list, not an error."""
    mock_system_info(server_version)
    respx.get("https://dhis2.example/api/jobConfigurations").mock(
        return_value=httpx.Response(200, json={"jobConfigurations": []})
    )
    client = Dhis2Client("https://dhis2.example", auth=BasicAuth(username="a", password="b"))
    try:
        await client.connect()
        assert await client.tasks.running("ANALYTICS_TABLE") == []
    finally:
        await client.close()
