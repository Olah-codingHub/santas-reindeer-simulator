"""Load and manage the simulator's reindeer roster."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable

from models import (
    ConditionAttributes,
    Personality,
    Reindeer,
    SkillAttributes,
    SpecialAbility,
)

DEFAULT_ROSTER_PATH = Path(__file__).resolve().parents[1] / "data" / "reindeer.json"

INITIAL_REINDEER_NAMES = (
    "Dasher",
    "Dancer",
    "Prancer",
    "Vixen",
    "Comet",
    "Cupid",
    "Donner",
    "Blitzen",
    "Rudolph",
)


class RosterError(ValueError):
    """Raised when roster data is missing, invalid or inconsistent."""


class RosterManager:
    """Store reindeer by name and provide safe roster access."""

    def __init__(self, reindeer: Iterable[Reindeer]) -> None:
        roster = list(reindeer)
        if not roster:
            raise RosterError("The roster cannot be empty.")

        self._reindeer_by_name: dict[str, Reindeer] = {}
        for member in roster:
            if not isinstance(member, Reindeer):
                raise TypeError("Every roster member must be a Reindeer.")

            key = member.name.casefold()
            if key in self._reindeer_by_name:
                raise RosterError(f"Duplicate reindeer name: {member.name}.")
            self._reindeer_by_name[key] = member

    @classmethod
    def load_initial_roster(
        cls,
        file_path: str | Path = DEFAULT_ROSTER_PATH,
    ) -> "RosterManager":
        """Load and validate the nine starting reindeer from a JSON file."""

        path = Path(file_path)
        try:
            with path.open("r", encoding="utf-8") as roster_file:
                raw_data = json.load(roster_file)
        except FileNotFoundError as error:
            raise RosterError(f"Roster file not found: {path}") from error
        except json.JSONDecodeError as error:
            raise RosterError(
                f"Roster file contains invalid JSON at line {error.lineno}, "
                f"column {error.colno}."
            ) from error
        except OSError as error:
            raise RosterError(f"Could not read roster file: {error}") from error

        if not isinstance(raw_data, list):
            raise RosterError("Roster JSON must contain a list of reindeer.")

        members = [cls._build_reindeer(item) for item in raw_data]
        manager = cls(members)
        actual_names = {member.name.casefold() for member in manager.get_all()}
        expected_names = {name.casefold() for name in INITIAL_REINDEER_NAMES}

        missing = expected_names - actual_names
        unexpected = actual_names - expected_names
        if missing or unexpected or len(members) != len(INITIAL_REINDEER_NAMES):
            details = []
            if missing:
                details.append("missing: " + ", ".join(sorted(missing)))
            if unexpected:
                details.append("unexpected: " + ", ".join(sorted(unexpected)))
            raise RosterError("Initial roster must contain exactly the nine "
                              "traditional reindeer (" + "; ".join(details) + ").")

        return manager

    @staticmethod
    def _build_reindeer(item: Any) -> Reindeer:
        """Convert one JSON object into validated model instances."""

        if not isinstance(item, dict):
            raise RosterError("Each reindeer entry must be a JSON object.")

        try:
            ability_data = item["ability"]
            if not isinstance(ability_data, dict):
                raise TypeError("ability must be an object")

            return Reindeer(
                name=item["name"],
                age=item.get("age", 5),
                ability=SpecialAbility(**ability_data),
                skills=SkillAttributes(**item.get("skills", {})),
                condition=ConditionAttributes(**item.get("condition", {})),
                personality=Personality(**item.get("personality", {})),
            )
        except (KeyError, TypeError, ValueError) as error:
            raise RosterError(f"Invalid reindeer entry: {error}") from error

    def get(self, name: str) -> Reindeer:
        """Return a reindeer by name, ignoring letter case."""

        if not isinstance(name, str):
            raise TypeError("Reindeer name must be a string.")
        key = name.strip().casefold()
        try:
            return self._reindeer_by_name[key]
        except KeyError as error:
            raise KeyError(f"No reindeer named '{name}' is in the roster.") from error

    def get_all(self) -> tuple[Reindeer, ...]:
        """Return all reindeer in their original roster order."""

        return tuple(self._reindeer_by_name.values())

    def get_names(self) -> tuple[str, ...]:
        """Return the names in roster order."""

        return tuple(member.name for member in self._reindeer_by_name.values())

    def __len__(self) -> int:
        return len(self._reindeer_by_name)
