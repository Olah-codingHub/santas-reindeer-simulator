"""Attribute models for the reindeer simulator."""

from dataclasses import dataclass
from typing import ClassVar


class BoundedScores:
    """Base class for attributes restricted to the range 0–100."""

    _score_fields: ClassVar[frozenset[str]] = frozenset()

    def __setattr__(self, name: str, value: int) -> None:
        if name in self._score_fields:
            if type(value) is not int:
                raise TypeError(f"{name} must be an integer.")

            if not 0 <= value <= 100:
                raise ValueError(f"{name} must be between 0 and 100.")

        object.__setattr__(self, name, value)


@dataclass
class SkillAttributes(BoundedScores):
    """The trainable skills of a reindeer."""

    _score_fields: ClassVar[frozenset[str]] = frozenset({
        "speed", "strength", "stamina", "agility",
        "intelligence", "focus", "navigation",
        "teamwork", "confidence", "morale"
    })

    speed: int = 50
    strength: int = 50
    stamina: int = 50
    agility: int = 50

    intelligence: int = 50
    focus: int = 50
    navigation: int = 50

    teamwork: int = 50
    confidence: int = 50
    morale: int = 50


@dataclass
class ConditionAttributes(BoundedScores):
    """The current physical and emotional condition of a reindeer."""

    _score_fields: ClassVar[frozenset[str]] = frozenset({
        "health", "fatigue", "happiness"
    })

    health: int = 100
    fatigue: int = 0
    happiness: int = 75
