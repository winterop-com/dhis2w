"""Map authoring helpers — `Dhis2Client.maps`.

A DHIS2 `Map` is a geographic-visualization container — a viewport
(longitude, latitude, zoom, basemap) plus an ordered list of
`MapView` layers rendered bottom-up. Each layer is either:

- **THEMATIC** (`layer="thematic"`) — choropleth (one fill colour per
  org unit, driven by a data dimension) or graduated symbols (size
  scales with the value). The most common layer type.
- **BOUNDARY** (`layer="boundary"`) — outline-only layer, typically
  used as a base below thematics.
- **FACILITY** (`layer="facility"`) — point markers for facility-level
  org units.
- **EARTH_ENGINE** / **EVENT** / **ORG_UNIT** — rarer layer types;
  supported via raw `MapView` construction.

Most day-to-day authoring only touches the thematic case: one data
element × one period × one org-unit level → a choropleth of Sierra
Leone's districts coloured by immunization coverage, say.
`MapLayerSpec` + `MapSpec` cover that case with sensible defaults;
drop to the `Map` / `MapView` models when you need the full knob set.

## Why `MapView` is hand-written here

`Map` is the generated model. `MapView` and the three enums it carries
(`ThematicMapType`, `OrganisationUnitSelectionMode`,
`MapViewRenderingStrategy`) are defined in this module so all three
version trees expose one layer shape whatever a release's
`/api/schemas` inventory holds. 2.41.9.x omits `mapView` from that
inventory, so a tree generated against those releases carries no
`MapView` at all; 2.41.10 and every later release list it. The wire
shape nested under `Map.mapViews[]` is the same on every major, so one
hand-written model serves all three trees.
`extra="allow"` keeps every field the Maps app writes that this model
does not name.

## Why always POST through `/api/metadata`

Same reason as `Visualization`: a direct `PUT /api/maps/{uid}` with
nested `mapViews` silently drops the derived `rows` / `columns` /
`filters` collections DHIS2 renders from. `POST /api/maps` is the
wrong path on every major — it answers 201 while discarding each
layer's `organisationUnits`, `organisationUnitLevels` and
`dataDimensionItems` — and `POST /api/mapViews` answers 405. Route
creates + updates through
`POST /api/metadata?importStrategy=CREATE_AND_UPDATE` so the importer
expands every dimension selector into the axes DHIS2 reads at render
time and persists each layer's references.
`MapsAccessor.create_from_spec` takes that path.
"""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from dhis2w_client._owned import OWNER_FIELDS, content_of
from dhis2w_client.generated.v43.common import Reference
from dhis2w_client.generated.v43.enums import AggregationType
from dhis2w_client.generated.v43.schemas import Map
from dhis2w_client.v43._collection import parse_collection
from dhis2w_client.v43.envelopes import WebMessageResponse
from dhis2w_client.v43.uids import generate_uid

if TYPE_CHECKING:
    from dhis2w_client.v43.client import Dhis2Client


_MAP_FIELDS: str = (
    "id,name,description,title,longitude,latitude,zoom,basemap,created,lastUpdated,"
    "mapViews[id,name,layer,thematicMapType,classes,colorLow,colorHigh,"
    "opacity,aggregationType,renderingStrategy,organisationUnitSelectionMode,"
    "dataDimensionItems[dataDimensionItemType,dataElement[id,name],"
    "indicator[id,name],programIndicator[id,name]],"
    "rawPeriods,organisationUnits[id,name],organisationUnitLevels]"
)


#: The axes DHIS2 derives from what a layer stores. Imported without their items, they clear it
#: (DHIS2_ISSUES.md #165).
_LAYER_AXES = ("columns", "rows", "filters")

#: The axes of a layer as a write takes them.
_LAYER_AXES_FIELDS = ",".join(
    f"{axis}[dimension,filter,legendSet[id],programStage[id],items[id,dimensionItemType]]" for axis in _LAYER_AXES
)


LayerKind = Literal["thematic", "boundary", "facility"]


class ThematicMapType(StrEnum):
    """How a thematic layer renders a value per organisation unit."""

    CHOROPLETH = "CHOROPLETH"
    BUBBLE = "BUBBLE"


class OrganisationUnitSelectionMode(StrEnum):
    """How a layer expands its selected organisation units."""

    SELECTED = "SELECTED"
    CHILDREN = "CHILDREN"
    DESCENDANTS = "DESCENDANTS"
    ACCESSIBLE = "ACCESSIBLE"
    CAPTURE = "CAPTURE"
    ALL = "ALL"


class MapViewRenderingStrategy(StrEnum):
    """How a layer spreads its periods across the map."""

    SINGLE = "SINGLE"
    SPLIT_BY_PERIOD = "SPLIT_BY_PERIOD"
    TIMELINE = "TIMELINE"


class MapView(BaseModel):
    """One layer of a DHIS2 `Map`, as nested under `Map.mapViews[]`.

    Names the fields the authoring helpers read and write; every other
    field the Maps app stores rides along through `extra="allow"`.
    """

    model_config = ConfigDict(extra="allow", populate_by_name=True)

    id: str | None = None
    name: str | None = None
    code: str | None = None
    description: str | None = None
    layer: str | None = None
    thematicMapType: ThematicMapType | None = None
    classes: int | None = None
    colorLow: str | None = None
    colorHigh: str | None = None
    colorScale: str | None = None
    opacity: float | None = None
    aggregationType: AggregationType | None = None
    renderingStrategy: MapViewRenderingStrategy | None = None
    organisationUnitSelectionMode: OrganisationUnitSelectionMode | None = None
    organisationUnits: list[Any] | None = None
    organisationUnitLevels: list[Any] | None = None
    dataDimensionItems: list[Any] | None = None
    rawPeriods: list[Any] | None = None
    periods: list[Any] | None = None
    legendSet: Reference | None = None
    program: Reference | None = None
    programStage: Reference | None = None
    eventClustering: bool | None = None
    eventPointColor: str | None = None
    eventPointRadius: int | None = None
    labels: bool | None = None
    hidden: bool | None = None
    sortOrder: int | None = None
    rowDimensions: list[Any] | None = None
    columnDimensions: list[Any] | None = None
    filterDimensions: list[Any] | None = None
    rows: list[Any] | None = None
    columns: list[Any] | None = None
    filters: list[Any] | None = None
    created: datetime | None = None
    lastUpdated: datetime | None = None
    createdBy: Reference | None = None
    lastUpdatedBy: Reference | None = None


class MapLayerSpec(BaseModel):
    """Typed builder for one `MapView` layer on a `Map`.

    Covers the common thematic-choropleth case with sensible defaults.
    Drop down to a raw `MapView` payload for the full knob surface
    (event layers, earth-engine, custom rendering strategies).
    """

    model_config = ConfigDict(frozen=True)

    layer_kind: LayerKind = "thematic"
    data_elements: list[str] = Field(default_factory=list)
    indicators: list[str] = Field(default_factory=list)
    periods: list[str] = Field(default_factory=list)
    organisation_units: list[str] = Field(default_factory=list)
    organisation_unit_levels: list[int] = Field(default_factory=list)
    organisation_unit_selection_mode: OrganisationUnitSelectionMode = OrganisationUnitSelectionMode.SELECTED
    thematic_map_type: ThematicMapType = ThematicMapType.CHOROPLETH
    classes: int = Field(default=5, ge=2, le=9)
    color_low: str = "#fef0d9"
    color_high: str = "#b30000"
    opacity: float = Field(default=1.0, ge=0.0, le=1.0)
    name: str | None = None
    legend_set: str | None = None

    def to_map_view(self) -> MapView:
        """Materialise this layer as a typed `MapView` the metadata importer accepts."""
        base: dict[str, Any] = {
            "layer": self.layer_kind,
            "opacity": self.opacity,
            "organisationUnits": [{"id": ou} for ou in self.organisation_units],
            "organisationUnitLevels": list(self.organisation_unit_levels),
            "organisationUnitSelectionMode": self.organisation_unit_selection_mode.value,
        }
        if self.name is not None:
            base["name"] = self.name
        if self.layer_kind == "thematic":
            data_dimension_items: list[dict[str, Any]] = [
                {"dataDimensionItemType": "DATA_ELEMENT", "dataElement": {"id": uid}} for uid in self.data_elements
            ]
            data_dimension_items.extend(
                {"dataDimensionItemType": "INDICATOR", "indicator": {"id": uid}} for uid in self.indicators
            )
            base.update(
                {
                    "thematicMapType": self.thematic_map_type.value,
                    "classes": self.classes,
                    "colorLow": self.color_low,
                    "colorHigh": self.color_high,
                    "dataDimensionItems": data_dimension_items,
                    "rawPeriods": list(self.periods),
                    "rowDimensions": ["ou"],
                    "columnDimensions": ["dx"],
                    "filterDimensions": ["pe"],
                },
            )
            if self.legend_set is not None:
                base["legendSet"] = {"id": self.legend_set}
        return MapView.model_validate(base)


class MapSpec(BaseModel):
    """Typed builder for a full `Map` — viewport + ordered layers."""

    model_config = ConfigDict(frozen=True)

    name: str = Field(..., min_length=1, max_length=230)
    description: str | None = None
    uid: str | None = None
    title: str | None = None
    longitude: float = Field(default=0.0, ge=-180.0, le=180.0)
    latitude: float = Field(default=0.0, ge=-90.0, le=90.0)
    zoom: int = Field(default=4, ge=0, le=20)
    basemap: str = "openStreetMap"
    layers: list[MapLayerSpec] = Field(..., min_length=1)

    def to_map(self) -> Map:
        """Materialise the typed `Map` DHIS2's metadata importer accepts."""
        map_views: list[dict[str, Any]] = [
            layer.to_map_view().model_dump(by_alias=True, exclude_none=True, mode="json") for layer in self.layers
        ]
        return Map.model_validate(
            {
                "id": self.uid or generate_uid(),
                "name": self.name,
                "description": self.description,
                "title": self.title,
                "longitude": self.longitude,
                "latitude": self.latitude,
                "zoom": self.zoom,
                "basemap": self.basemap,
                "mapViews": map_views,
            },
        )


class MapsAccessor:
    """`Dhis2Client.maps` — workflow helpers over `/api/maps`."""

    def __init__(self, client: Dhis2Client) -> None:
        """Bind to the sharing client."""
        self._client = client

    async def list_all(self) -> list[Map]:
        """List every Map on the instance, sorted by name."""
        raw = await self._client.get_raw(
            "/api/maps",
            params={"fields": "id,name,description,zoom,lastUpdated", "order": "name:asc", "paging": "false"},
        )
        return parse_collection(raw, "maps", Map)

    async def get(self, uid: str) -> Map:
        """Fetch one Map with every `mapViews` layer resolved inline."""
        raw = await self._client.get_raw(f"/api/maps/{uid}", params={"fields": _MAP_FIELDS})
        return Map.model_validate(raw)

    async def create_from_spec(self, spec: MapSpec) -> Map:
        """Build a Map from a spec and POST via `/api/metadata`.

        Route through the metadata importer so derived axes populate.
        A direct `PUT /api/maps/{uid}` with nested `mapViews` silently
        drops `rows` / `columns` / `filters` — don't take that shortcut.
        """
        m = spec.to_map()
        if m.id is None:
            raise ValueError("MapSpec did not assign a UID — check to_map()")
        body = {"maps": [m.model_dump(by_alias=True, exclude_none=True, mode="json")]}
        await self._client.post(
            "/api/metadata",
            body,
            params={"importStrategy": "CREATE_AND_UPDATE", "atomicMode": "ALL"},
            model=WebMessageResponse,
        )
        return await self.get(m.id)

    async def clone(
        self,
        source_uid: str,
        *,
        new_name: str,
        new_uid: str | None = None,
        new_description: str | None = None,
    ) -> Map:
        """Duplicate an existing Map with a fresh UID + new name.

        Copies the viewport and every property of every layer, so the clone
        renders identically. The code, sharing, translations and attribute
        values stay with the source, and the importer assigns each layer an
        id of its own.
        """
        fields = f"{OWNER_FIELDS},mapViews[{OWNER_FIELDS},{_LAYER_AXES_FIELDS}]"
        payload = content_of(await self._client.get_raw(f"/api/maps/{source_uid}", params={"fields": fields}))
        target_uid = new_uid or generate_uid()
        payload["id"] = target_uid
        payload["name"] = new_name
        if new_description is not None:
            payload["description"] = new_description
        layers = [content_of(layer) for layer in payload.get("mapViews") or []]
        payload["mapViews"] = layers
        # DHIS2 stores a layer's fixed periods only when they come on its axes, and the metadata import
        # loses the data items of a layer that has axes, so such a map goes to its own endpoint
        # (DHIS2_ISSUES.md #138). Any other map is imported from the stored properties.
        if any(layer.get("periods") for layer in layers):
            await self._client.post("/api/maps", payload, model=WebMessageResponse)
            return await self.get(target_uid)
        for layer in layers:
            for axis in _LAYER_AXES:
                layer.pop(axis, None)
        await self._client.post(
            "/api/metadata",
            {"maps": [payload]},
            params={"importStrategy": "CREATE_AND_UPDATE", "atomicMode": "ALL"},
            model=WebMessageResponse,
        )
        return await self.get(target_uid)

    async def delete(self, uid: str) -> None:
        """DELETE a Map by UID."""
        await self._client.resources.maps.delete(uid)


__all__ = [
    "LayerKind",
    "MapLayerSpec",
    "MapSpec",
    "MapView",
    "MapViewRenderingStrategy",
    "MapsAccessor",
    "OrganisationUnitSelectionMode",
    "ThematicMapType",
]
