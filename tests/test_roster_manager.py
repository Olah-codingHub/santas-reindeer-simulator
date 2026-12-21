"""Tests for loading and accessing the initial reindeer roster."""

import json
from pathlib import Path

import pytest

from managers import RosterError, RosterManager


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ROSTER_PATH = PROJECT_ROOT / "data" / "reindeer.json"


def test_loads_all_nine_reindeer() -> None:
    roster = RosterManager.load_initial_roster(ROSTER_PATH)

    assert len(roster) == 9
    assert roster.get_names() == (
        "Dasher", "Dancer", "Prancer", "Vixen", "Comet",
        "Cupid", "Donner", "Blitzen", "Rudolph",
    )


def test_reindeer_have_individual_starting_skills() -> None:
    roster = RosterManager.load_initial_roster(ROSTER_PATH)

    assert roster.get("Dasher").skills.speed > roster.get("Donner").skills.speed
    assert roster.get("Donner").skills.stamina > roster.get("Dasher").skills.stamina
    assert roster.get("Rudolph").skills.navigation == 98


def test_lookup_is_case_insensitive() -> None:
    roster = RosterManager.load_initial_roster(ROSTER_PATH)

    assert roster.get("rUdOlPh").name == "Rudolph"


def test_unknown_reindeer_raises_key_error() -> None:
    roster = RosterManager.load_initial_roster(ROSTER_PATH)

    with pytest.raises(KeyError, match="No reindeer named"):
        roster.get("Unknown")


def test_missing_roster_file_raises_clear_error(tmp_path: Path) -> None:
    with pytest.raises(RosterError, match="not found"):
        RosterManager.load_initial_roster(tmp_path / "missing.json")


def test_invalid_attribute_in_json_is_rejected(tmp_path: Path) -> None:
    data = json.loads(ROSTER_PATH.read_text(encoding="utf-8"))
    data[0]["skills"]["speed"] = 101
    invalid_path = tmp_path / "invalid_roster.json"
    invalid_path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(RosterError, match="between 0 and 100"):
        RosterManager.load_initial_roster(invalid_path)
