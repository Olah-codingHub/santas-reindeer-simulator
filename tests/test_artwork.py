"""Tests for loading and validating representative reindeer artwork."""

from pathlib import Path

import pytest

from interface.artwork_display import (
    ArtworkNotFoundError,
    ArtworkValidationError,
    display_reindeer_artwork,
    load_reindeer_artwork,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ARTWORK_DIRECTORY = PROJECT_ROOT / "data" / "artwork" / "reindeer"


def test_loads_rudolph_artwork_from_project_assets() -> None:
    artwork = load_reindeer_artwork("Rudolph")

    assert artwork.strip()
    assert len(artwork.splitlines()) == 80
    assert max(map(len, artwork.splitlines())) <= 120


def test_reindeer_name_matching_is_case_insensitive() -> None:
    assert load_reindeer_artwork("RUDOLPH") == load_reindeer_artwork("rudolph")


def test_unknown_reindeer_artwork_raises_clear_error() -> None:
    with pytest.raises(ArtworkNotFoundError, match="No artwork found"):
        load_reindeer_artwork("Unknown")


def test_invalid_reindeer_identifier_is_rejected() -> None:
    with pytest.raises(ValueError, match="letters only"):
        load_reindeer_artwork("../rudolph")


def test_non_ascii_artwork_is_rejected(tmp_path: Path) -> None:
    (tmp_path / "rudolph.txt").write_text("reindeer ☃", encoding="utf-8")

    with pytest.raises(ArtworkValidationError, match="ASCII"):
        load_reindeer_artwork("Rudolph", tmp_path)


def test_artwork_wider_than_120_columns_is_rejected(tmp_path: Path) -> None:
    (tmp_path / "rudolph.txt").write_text("x" * 121, encoding="ascii")

    with pytest.raises(ArtworkValidationError, match="121 columns"):
        load_reindeer_artwork("Rudolph", tmp_path)


def test_artwork_longer_than_80_lines_is_rejected(tmp_path: Path) -> None:
    (tmp_path / "rudolph.txt").write_text("\n".join(["x"] * 81), encoding="ascii")

    with pytest.raises(ArtworkValidationError, match="81 lines"):
        load_reindeer_artwork("Rudolph", tmp_path)


def test_display_writes_artwork_to_supplied_stream(tmp_path: Path) -> None:
    (tmp_path / "rudolph.txt").write_text(" /\\\n(oo)\n", encoding="ascii")
    from io import StringIO

    output = StringIO()
    display_reindeer_artwork("Rudolph", tmp_path, output)

    assert output.getvalue() == " /\\\n(oo)\n"


def test_missing_artwork_is_reported_without_crashing_other_code(
    tmp_path: Path,
) -> None:
    with pytest.raises(ArtworkNotFoundError):
        load_reindeer_artwork("Dasher", tmp_path)
