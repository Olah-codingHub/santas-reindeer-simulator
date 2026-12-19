
"""Tests for the reindeer models."""

import pytest

from models import (
    Reindeer,
    SpecialAbility,
    SkillAttributes,
    ConditionAttributes,
    Personality,
)


@pytest.fixture
def reindeer() -> Reindeer:
    """Create a reindeer for testing."""

    ability = SpecialAbility(
        identifier="lightning_sprint",
        name="Lightning Sprint",
        description="Temporarily increases running speed."
    )

    return Reindeer(
        name="Dasher",
        ability=ability
    )


def test_reindeer_initialisation(reindeer: Reindeer) -> None:
    assert reindeer.name == "Dasher"
    assert reindeer.level == 1
    assert reindeer.experience == 0


def test_default_attributes(reindeer: Reindeer) -> None:
    assert reindeer.skills.speed == 50
    assert reindeer.condition.health == 100
    assert reindeer.condition.fatigue == 0


def test_invalid_skill_value() -> None:
    with pytest.raises(ValueError):
        SkillAttributes(speed=120)


def test_invalid_condition_value() -> None:
    with pytest.raises(ValueError):
        ConditionAttributes(health=-10)


def test_invalid_personality_value() -> None:
    with pytest.raises(ValueError):
        Personality(discipline=150)


def test_attribute_validation_after_creation(
    reindeer: Reindeer
) -> None:
    with pytest.raises(ValueError):
        reindeer.skills.speed = 150


def test_experience_gain(reindeer: Reindeer) -> None:
    reindeer.gain_experience(50)

    assert reindeer.experience == 50


def test_negative_experience_rejected(
    reindeer: Reindeer
) -> None:
    with pytest.raises(ValueError):
        reindeer.gain_experience(-10)


def test_independent_reindeer_attributes(
    reindeer: Reindeer
) -> None:
    second_reindeer = Reindeer(
        name="Dancer",
        ability=SpecialAbility(
            identifier="agile_movement",
            name="Agile Movement",
            description="Improves agility."
        )
    )

    reindeer.skills.speed = 90

    assert second_reindeer.skills.speed == 50
