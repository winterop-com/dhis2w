"""Fetch /api/system/info and /api/schemas to build a SchemasManifest."""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any

from dhis2w_client import AuthProvider
from pydantic import BaseModel, Field, model_validator

if TYPE_CHECKING:
    # Annotation-only at module scope; the runtime import is deferred into
    # `discover()` so importing this module (e.g. via `d2w dev codegen`'s
    # registration) doesn't pull the heavy v42 client + generated OAS tree.
    from dhis2w_client.v42.client import Dhis2Client

_VERSION_RE = re.compile(r"^(\d+)\.(\d+)")

# DHIS2 /api/schemas exposes per-property metadata we want in the generated
# models as docstrings + pydantic Field constraints:
# - `owner`      who owns the relationship. A DataElement has `dataElementGroups`
#                but owner=false there — DataElementGroup.dataElements is the
#                writable side. Without this, generated models look symmetric
#                when the API isn't.
# - `required`   drives whether the field is Optional.
# - `readable`/`writable`/`persisted` — signals for clients building forms
#                or round-tripping updates.
# - `unique`     worth flagging in the docstring (uid, code, name typically).
# - `collectionName` the JSON key of a collection. `OrganisationUnit.child` is
#                `children` on the wire, which neither `name` nor a plural of it says.
# - `min`/`max`  length bounds for strings / value bounds for numerics.
# - `itemKlass`/`itemPropertyType` — element type for collections.
_SCHEMAS_FIELDS = (
    "fields=name,plural,singular,displayName,apiEndpoint,metadata,klass,persisted,"
    "properties[name,fieldName,collectionName,propertyType,klass,itemKlass,itemPropertyType,"
    "collection,simple,constants,owner,required,readable,writable,persisted,"
    "unique,min,max]"
)


class SchemaProperty(BaseModel):
    """One property declaration inside a DHIS2 schema."""

    name: str | None = None
    fieldName: str | None = None
    collectionName: str | None = None
    propertyType: str | None = None
    klass: str | None = None
    itemKlass: str | None = None
    itemPropertyType: str | None = None
    collection: bool = False
    simple: bool = True
    constants: list[str] | None = None
    # Relationship / persistence metadata — used for docstrings and to flag
    # non-writable inverse sides of many-to-many relationships.
    owner: bool = False
    required: bool = False
    readable: bool = True
    writable: bool = True
    persisted: bool = True
    unique: bool = False
    min: float | None = None
    max: float | None = None


class Schema(BaseModel):
    """A single metadata type exposed by /api/schemas."""

    name: str
    plural: str | None = None
    singular: str | None = None
    displayName: str | None = None
    apiEndpoint: str | None = None
    metadata: bool = False
    persisted: bool = True
    klass: str | None = None
    properties: list[SchemaProperty] = Field(default_factory=list)


class SchemasManifest(BaseModel):
    """Captured /api/system/info + /api/schemas at a point in time."""

    raw_version: str
    version_key: str
    schemas: list[Schema]

    @model_validator(mode="after")
    def _canonicalize_order(self) -> SchemasManifest:
        """Sort schemas and per-schema properties so the manifest is byte-stable across re-fetches.

        DHIS2's /api/schemas response order is not contractual; without this, every regeneration
        reshuffles the manifest JSON and inflates diffs.
        """
        for schema in self.schemas:
            schema.properties.sort(key=lambda property_spec: (property_spec.name or "", property_spec.fieldName or ""))
        self.schemas.sort(key=lambda schema: (schema.klass or "", schema.name))
        return self


async def discover(url: str, auth: AuthProvider, *, follow_redirects_with_auth: bool = False) -> SchemasManifest:
    """Fetch system info and schemas from a live DHIS2 instance.

    `follow_redirects_with_auth` adopts whatever URL `url` redirects to, as
    `Dhis2Client` does; it is what lets a version alias such as
    `https://play.dhis2.org/2.43` reach the demo it currently points at.
    """
    from dhis2w_client.v42.client import Dhis2Client

    resolved_url = await resolve_base_url(url, follow_redirects_with_auth=follow_redirects_with_auth)
    client = Dhis2Client(base_url=resolved_url, auth=auth, allow_version_fallback=True)
    try:
        info = await _system_info_without_version_gate(client)
        raw_version = str(info.get("version", ""))
        version_key = version_key_from_raw(raw_version)
        schemas_response = await client.get_raw(f"/api/schemas?{_SCHEMAS_FIELDS}")
        schemas = [Schema.model_validate(item) for item in schemas_response.get("schemas", [])]
        for schema in schemas:
            schema.apiEndpoint = _strip_host(schema.apiEndpoint)
    finally:
        await client.close()
    return SchemasManifest(raw_version=raw_version, version_key=version_key, schemas=schemas)


def _strip_host(endpoint: str | None) -> str | None:
    """Reduce a fully-qualified apiEndpoint to its `/api/...` path.

    DHIS2's `/api/schemas` returns absolute URLs pinned to whatever host the
    request hit — `https://play.im.dhis2.org/stable-2-43-2/api/dataElements` for
    the public play instance, `http://localhost:8080/api/dataElements` for a
    root-hosted dev stack. The committed manifest is consumed by callers who
    don't care which instance produced it, so drop everything before `/api/`.
    """
    if endpoint is None or not endpoint.startswith(("http://", "https://")):
        return endpoint
    marker = endpoint.find("/api/")
    return endpoint[marker:] if marker != -1 else None


async def resolve_base_url(url: str, *, follow_redirects_with_auth: bool = False) -> str:
    """Resolve the canonical DHIS2 base URL behind `url` the same way `Dhis2Client.connect()` does."""
    from dhis2w_client.v42.client import Dhis2Client

    return await Dhis2Client._resolve_canonical_base_url(  # noqa: SLF001 — codegen bypasses connect(), so resolve here
        url, trust_target=follow_redirects_with_auth
    )


async def _system_info_without_version_gate(client: Dhis2Client) -> dict[str, Any]:
    """Open the HTTP pool and fetch /api/system/info, bypassing version dispatch."""
    if client._http is None:  # noqa: SLF001 — intentional reach into client internals for codegen
        import httpx2

        client._http = httpx2.AsyncClient(base_url=client.base_url, timeout=httpx2.Timeout(30.0, connect=60.0))  # noqa: SLF001
    return await client.get_raw("/api/system/info")


def version_key_from_raw(raw_version: str) -> str:
    """Map a DHIS2 version string (`2.43.1`, `2.44-SNAPSHOT`) to its tree key (`v43`, `v44`)."""
    match = _VERSION_RE.match(raw_version)
    if not match:
        raise ValueError(f"could not parse DHIS2 version from {raw_version!r}")
    return f"v{int(match.group(2))}"
