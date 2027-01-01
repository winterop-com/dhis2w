"""Which of an App Hub app's published versions a given DHIS2 can take."""

from __future__ import annotations

import re
from collections.abc import Iterable
from typing import Protocol


class HubVersionLike(Protocol):
    """What every version tree's `AppHubVersion` carries about one published version."""

    version: str | None
    channel: str | None
    min_dhis2_version: str | None
    max_dhis2_version: str | None


def version_key(value: str | None) -> tuple[int, ...]:
    """Parse `'1.2.3'` to `(1, 2, 3)` for comparison; `(0, 0, 0)` when missing or not numeric."""
    if not value or not re.fullmatch(r"\d+(\.\d+)*", value):
        return (0, 0, 0)
    return tuple(int(part) for part in value.split("."))


def newest_installable[VersionT: HubVersionLike](
    versions: Iterable[VersionT], *, server_version: str | None
) -> VersionT | None:
    """Return the highest stable version whose DHIS2 range holds `server_version`, or None when there is none."""
    major = _dhis2_major(server_version)
    installable = [
        version
        for version in versions
        if (version.channel or "stable").lower() == "stable" and _in_range(major, version)
    ]
    return max(installable, key=lambda version: version_key(version.version), default=None)


def _in_range(major: int | None, version: HubVersionLike) -> bool:
    """Compare DHIS2 majors, since the App Hub states `2.40` and a server answers `2.43.1`."""
    if major is None:
        return True
    lowest = _dhis2_major(version.min_dhis2_version)
    highest = _dhis2_major(version.max_dhis2_version)
    return (lowest is None or lowest <= major) and (highest is None or major <= highest)


def _dhis2_major(value: str | None) -> int | None:
    """Read `43` from `2.43`, `2.43.1`, `2.44-SNAPSHOT` or `43.1`; None for an open end."""
    found = re.match(r"(?:2\.)?(\d+)", value or "")
    return int(found.group(1)) if found else None
