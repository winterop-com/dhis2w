"""Edit one metadata object without losing what the edit does not name — shared across version trees.

A DHIS2 `PUT` and a `CREATE_AND_UPDATE` metadata import replace the whole object: a property the body
leaves out is reset, sharing and translations included. An accessor's `get` asks for the fields its
callers read, never for all of them, so a model that came from it cannot be written back as it is.

`read_owned` reads every property the object owns (`fields=:owner`), and `owned_with_changes` lays a
model's own fields over that, which is the body every `update`, `rename` and `add_*` sends. Nothing here
differs between DHIS2 versions, so it is one module rather than a copy per tree.
"""

from __future__ import annotations

from typing import Any, Protocol

from pydantic import BaseModel

#: Every property DHIS2 stores on an object, as a field selector.
OWNER_FIELDS = ":owner"

#: The link tables an accessor reads only some columns of, and the reference that tells their rows apart.
_LINK_ROW_KEYS: dict[str, str] = {
    "programTrackedEntityAttributes": "trackedEntityAttribute",
    "programStageDataElements": "dataElement",
    "trackedEntityTypeAttributes": "trackedEntityAttribute",
}


class RawReader(Protocol):
    """The one client method a read needs, which every version's `Dhis2Client` carries."""

    async def get_raw(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """GET a path and return the parsed JSON object."""
        ...


async def read_owned(client: RawReader, path: str) -> dict[str, Any]:
    """Read every property the object at `path` owns, as the JSON object a full write sends back."""
    return await client.get_raw(path, params={"fields": OWNER_FIELDS})


async def owned_with_changes(client: RawReader, path: str, changes: BaseModel) -> dict[str, Any]:
    """Read the object at `path` and lay the fields `changes` carries over it.

    A field set to `None` is cleared, and a field that was never set keeps what DHIS2 holds.
    """
    return overlay_changes(await read_owned(client, path), changes)


def overlay_changes(owned: dict[str, Any], changes: BaseModel) -> dict[str, Any]:
    """Return `owned` with the fields set on `changes` in place, and the ones set to `None` removed.

    A list replaces the stored one, so leaving a row out removes it. The rows of a link table that
    stay keep the columns `changes` does not state.
    """
    stated = changes.model_dump(by_alias=True, exclude_unset=True, mode="json")
    written = changes.model_dump(by_alias=True, exclude_unset=True, exclude_none=True, mode="json")
    body = {key: value for key, value in owned.items() if key not in stated or stated[key] is not None}
    for key, value in written.items():
        reference = _LINK_ROW_KEYS.get(key)
        body[key] = value if reference is None else _rows_with_stored_columns(owned.get(key), value, reference)
    return body


def _rows_with_stored_columns(stored: Any, rows: Any, reference: str) -> Any:
    """Lay each row over the stored row pointing at the same object, in the order the new rows come in."""
    if not isinstance(stored, list) or not isinstance(rows, list):
        return rows
    by_reference = {uid: row for row in stored if (uid := _referenced_uid(row, reference)) is not None}
    return [
        {**by_reference.get(_referenced_uid(row, reference) or "", {}), **row} if isinstance(row, dict) else row
        for row in rows
    ]


def _referenced_uid(row: Any, reference: str) -> str | None:
    """Return the UID a link row points at, or `None` when it names none."""
    target = row.get(reference) if isinstance(row, dict) else None
    uid = target.get("id") if isinstance(target, dict) else None
    return uid if isinstance(uid, str) else None


#: What belongs to one stored object rather than to its content: identity, unique values, ownership, access.
_NOT_COPIED = frozenset(
    {
        "id",
        "uid",
        "code",
        "href",
        "created",
        "createdBy",
        "lastUpdated",
        "lastUpdatedBy",
        "user",
        "access",
        "sharing",
        "attributeValues",
        "translations",
        "favorite",
        "favorites",
        "interpretations",
        "subscribed",
        "subscribers",
    }
)


def content_of(owned: dict[str, Any]) -> dict[str, Any]:
    """Return what a copy of an object carries over: its content, without what only the original may hold."""
    return {key: value for key, value in owned.items() if key not in _NOT_COPIED}
