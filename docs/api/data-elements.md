# Data elements

Three accessors on `Dhis2Client` for the DataElement triple, matching the canonical DHIS2 resource names:

| Accessor | API path | Purpose |
| --- | --- | --- |
| `client.data_elements` | `/api/dataElements` | Atoms of aggregate + tracker data capture. CRUD + rename + legend-set edits. |
| `client.data_element_groups` | `/api/dataElementGroups` | Thematic groupings of DEs (vaccines, ANC indicators, HIV indicators). Per-item membership add/remove. |
| `client.data_element_group_sets` | `/api/dataElementGroupSets` | Analytics dimensions collecting groups ("Vaccine stock", "HIV programme axis"). |

Generic CRUD is still available on the generated accessors (`client.resources.data_elements` + friends). The hand-written accessors layer the keyword-arg creation shapes, partial-update renames, and per-item membership shortcuts that production flows reach for every day.

## An edit keeps what it does not name

DHIS2 replaces the whole object on a `PUT`: a property the body leaves out is reset, sharing and translations included. Every hand-written `rename`, `set_*`, `add_*`, `remove_*`, `reorder`, `move` and `update`, on this accessor and on every other metadata accessor, therefore reads the object with `fields=:owner` first and changes only what the call names.

`update(model)` follows the same rule, so a model that came from `get()`, which reads a selection of fields, is safe to hand back. A field the model never set keeps its stored value, and a field set to `None` is cleared:

```python
element = await client.data_elements.get("fbfJHSPpUQD")
element.name = "Penta1 doses given"
element.description = None  # clears the description
await client.data_elements.update(element)  # sharing, translations and style stay as they were
```

A list on the model is the whole list: a row left out is removed. The generated `client.resources.data_elements.update(...)` sends exactly the body it is given.

## No `*Spec` builder

Same design decision as the organisation-unit surface: keyword args on the accessor rather than a spec-over-model hop. `client.data_elements.create(name=..., value_type=..., ...)` dumps a plain dict at the HTTP boundary. The DataElement wire shape doesn't need transformation work (no chart-type-aware placement, no enum fan-out, no inline children with synthesised UIDs), so kwargs are the right call here — see the [Legend sets doc](legend-sets.md#legendsetspec-legendspec-the-builder-pattern) for the rule on when reaching for a `*Spec` is the right shape.

## Worked example

```python
from dhis2w_client.generated.v43.enums import DataElementDomain, ValueType

async with Dhis2Client(...) as client:
    de = await client.data_elements.create(
        name="BCG doses given (<1y)",
        short_name="BCG <1y",
        value_type=ValueType.NUMBER,
        domain_type=DataElementDomain.AGGREGATE,
        legend_set_uids=["LsDoseBand1"],
    )

    group = await client.data_element_groups.create(
        name="Immunization indicators",
        short_name="Immun Ind",
    )
    await client.data_element_groups.add_members(group.id, data_element_uids=[de.id])

    dimension = await client.data_element_group_sets.create(
        name="Programme area",
        short_name="Prog Area",
    )
    await client.data_element_group_sets.add_groups(dimension.id, group_uids=[group.id])
```

`create` defaults the `categoryCombo` to the instance default (`client.system.default_category_combo_uid()`); override via `category_combo_uid=` when you have a disaggregation.

## CLI

```bash
d2w metadata list dataElements --filter domainType:eq:AGGREGATE
d2w metadata data-elements create --name "BCG doses" --short-name "BCG" --value-type NUMBER --legend-set LsDoseBand1
d2w metadata data-element-groups create --name "Vaccines" --short-name "Vacc"
d2w metadata data-element-groups add-members <GROUP_UID> --data-element <DE_UID>
d2w metadata data-element-group-sets create --name "Programme area" --short-name "ProgArea"
d2w metadata data-element-group-sets add-groups <SET_UID> --group <GROUP_UID>
```

Every `list` has an `ls` alias; every destructive verb accepts `--yes` / `-y`.

## MCP

Eighteen tools: `metadata_data_element_{list,get,create,rename,set_legend_sets,delete}`, `metadata_data_element_group_{list,get,members,create,add_members,remove_members,delete}`, `metadata_data_element_group_set_{list,get,create,add_groups,remove_groups,delete}`.

::: dhis2w_client.v43.data_elements

::: dhis2w_client.v43.data_element_groups

::: dhis2w_client.v43.data_element_group_sets
