# Reindeer roster additions

These are new files only. They do not replace or modify any existing project files.

## Copy into the project

Copy the folders in this bundle into the root of `santas-reindeer-simulator-main`:

- `managers/__init__.py`
- `managers/roster_manager.py`
- `data/reindeer.json`
- `tests/test_roster_manager.py`

The existing project does not currently have a `managers` folder or a `data/reindeer.json` file, so these paths are new.

## Run the tests

From the project root, run:

```bash
python -m pytest -q
```

The roster additions were tested against the supplied project and all 24 tests passed (the original 18 plus 6 new roster tests).

## Try the roster manually

From the project root, run Python and enter:

```python
from managers import RosterManager

roster = RosterManager.load_initial_roster()
print(roster.get_names())
print(roster.get("Rudolph").ability.name)
print(roster.get("Dasher").skills.speed)
```

## Design notes

- The nine starting reindeer are loaded from JSON rather than hardcoded into the manager.
- Each reindeer is converted into the existing model classes, so the model's validation remains the source of truth.
- `RosterManager` keeps one shared object per reindeer and provides case-insensitive lookup.
- Starting skill and personality values are provisional balancing values. They are deliberately distinct to give each reindeer an initial identity; they can be tuned later.
- The existing `confidence` fields in `SkillAttributes` and `Personality` are both retained. This addition does not change your existing models or make that design decision for you.
