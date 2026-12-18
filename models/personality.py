
"""Personality model for individual reindeer."""

from dataclasses import dataclass
from typing import ClassVar

from .attributes import BoundedScores


@dataclass
class Personality(BoundedScores):
    """Represents a reindeer's underlying personality."""

    _score_fields: ClassVar[frozenset[str]] = frozenset({
        "confidence", "discipline", "sociability"
    })

    confidence: int = 50
    discipline: int = 50
    sociability: int = 50

