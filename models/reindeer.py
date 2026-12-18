
"""Main reindeer model."""

from dataclasses import dataclass, field

from .ability import SpecialAbility
from .attributes import SkillAttributes, ConditionAttributes
from .personality import Personality


@dataclass
class Reindeer:
    """Represents an individual reindeer."""

    name: str
    ability: SpecialAbility

    skills: SkillAttributes = field(
        default_factory=SkillAttributes
    )

    condition: ConditionAttributes = field(
        default_factory=ConditionAttributes
    )

    personality: Personality = field(
        default_factory=Personality
    )

    # Progression
    age: int = 5
    level: int = 1
    experience: int = 0

    # Historical records
    flights_completed: int = 0
    competition_wins: int = 0
    training_sessions_completed: int = 0

    def __post_init__(self) -> None:
        """Validate the initial reindeer data."""

        self.name = self.name.strip()

        if not self.name:
            raise ValueError("Reindeer name cannot be empty.")

        if not isinstance(self.ability, SpecialAbility):
            raise TypeError("Ability must be a SpecialAbility.")

        if type(self.age) is not int or self.age < 1:
            raise ValueError("Age must be a positive integer.")

        if type(self.level) is not int or self.level < 1:
            raise ValueError("Level must be at least 1.")

        counters = {
            "experience": self.experience,
            "flights_completed": self.flights_completed,
            "competition_wins": self.competition_wins,
            "training_sessions_completed":
                self.training_sessions_completed
        }

        for counter_name, value in counters.items():
            if type(value) is not int or value < 0:
                raise ValueError(
                    f"{counter_name} must be a non-negative integer."
                )

    def gain_experience(self, amount: int) -> None:
        """Award experience points to the reindeer."""

        if type(amount) is not int or amount < 0:
            raise ValueError(
                "Experience gained must be a non-negative integer."
            )

        self.experience += amount

