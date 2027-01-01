# Option sets

`client.option_sets` — CRUD + bulk-sync over `/api/optionSets`. An `OptionSet` is a controlled-vocabulary list of `Option` values (e.g. "Yes / No / Unknown"); referenced by `DataElement.optionSet` and `TrackedEntityAttribute.optionSet` to constrain captured values.

```python
async with Dhis2Client(...) as client:
    option_set = await client.option_sets.get_by_code("YES_NO_UNKNOWN")
    report = await client.option_sets.upsert_options(
        option_set.id,
        [
            OptionSpec(code="Y", name="Yes"),
            OptionSpec(code="N", name="No"),
            OptionSpec(code="U", name="Unknown"),
        ],
    )
    # `report` is an `UpsertReport` listing the codes added, updated, removed and skipped.
```

`upsert_options()` compares the given options with the set and issues only the writes needed, which suits a scheduled sync from an external code list. The list may be part of the set:

- An option named without a `sort_order` keeps the position it has, and a new one goes after the last.
- An updated option keeps its description, style, translations and attribute values.
- Options the list does not name stay, unless `remove_missing=True`.

Creating and deleting option sets goes through the generated `client.resources.option_sets`.

Worked example: [`examples/client/options_integration.py`](https://github.com/winterop-com/dhis2w/blob/main/examples/client/options_integration.py).

::: dhis2w_client.v43.option_sets
