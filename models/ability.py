
"""Special ability model for the reindeer simulator."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SpecialAbility:
    """Describes a unique reindeer ability."""

    identifier: str
    name: str
    description: str

    def __post_init__(self) -> None:
        if not self.identifier.strip():
            raise ValueError("Ability identifier cannot be empty.")

        if not self.name.strip():
            raise ValueError("Ability name cannot be empty.")

        if not self.description.strip():
            raise ValueError("Ability description cannot be empty.")
