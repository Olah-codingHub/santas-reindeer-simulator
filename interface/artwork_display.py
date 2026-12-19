"""Load and display static ASCII artwork for individual reindeer."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import TextIO

DEFAULT_ARTWORK_DIRECTORY = (
    Path(__file__).resolve().parents[1] / "data" / "artwork" / "reindeer"
)
MAX_ARTWORK_WIDTH = 120
MAX_ARTWORK_LINES = 80


class ArtworkError(Exception):
    """Base exception for artwork loading and validation errors."""


class ArtworkNotFoundError(ArtworkError):
    """Raised when a reindeer's artwork asset does not exist."""


class ArtworkValidationError(ArtworkError):
    """Raised when an artwork asset does not meet the text specification."""


def _normalise_reindeer_name(reindeer_name: str) -> str:
    """Convert a reindeer name to a safe, lowercase asset identifier."""

    if not isinstance(reindeer_name, str):
        raise TypeError("Reindeer name must be a string.")

    identifier = reindeer_name.strip().lower()
    if not identifier or re.fullmatch(r"[a-z]+", identifier) is None:
        raise ValueError("Reindeer name must contain letters only.")

    return identifier


def _validate_artwork(artwork: str, asset_path: Path) -> None:
    """Check that an artwork asset follows the agreed ASCII constraints."""

    if not artwork.strip():
        raise ArtworkValidationError(
            f"Artwork asset is empty: {asset_path.name}"
        )

    if not artwork.isascii():
        raise ArtworkValidationError(
            f"Artwork must contain ASCII characters only: {asset_path.name}"
        )

    lines = artwork.splitlines()
    if len(lines) > MAX_ARTWORK_LINES:
        raise ArtworkValidationError(
            f"Artwork has {len(lines)} lines; maximum is {MAX_ARTWORK_LINES}: "
            f"{asset_path.name}"
        )

    widest_line = max((len(line) for line in lines), default=0)
    if widest_line > MAX_ARTWORK_WIDTH:
        raise ArtworkValidationError(
            f"Artwork is {widest_line} columns wide; maximum is "
            f"{MAX_ARTWORK_WIDTH}: {asset_path.name}"
        )

    if any(not character.isprintable() for character in artwork if character != "\n"):
        raise ArtworkValidationError(
            f"Artwork contains terminal control characters: {asset_path.name}"
        )


def load_reindeer_artwork(
    reindeer_name: str,
    artwork_directory: Path | str | None = None,
) -> str:
    """Load one reindeer's validated ASCII illustration.

    Args:
        reindeer_name: Reindeer name, matched without regard to case.
        artwork_directory: Optional directory override, primarily for tests.

    Returns:
        The artwork text without its final newline.

    Raises:
        ArtworkNotFoundError: If the named asset is not present.
        ArtworkValidationError: If the asset violates the artwork specification.
        TypeError: If ``reindeer_name`` is not a string.
        ValueError: If ``reindeer_name`` is not a valid identifier.
    """

    identifier = _normalise_reindeer_name(reindeer_name)
    directory = Path(artwork_directory) if artwork_directory else DEFAULT_ARTWORK_DIRECTORY
    asset_path = directory / f"{identifier}.txt"

    try:
        artwork = asset_path.read_text(encoding="ascii")
    except FileNotFoundError as error:
        raise ArtworkNotFoundError(
            f"No artwork found for '{reindeer_name}'. Expected: {asset_path}"
        ) from error
    except OSError as error:
        raise ArtworkError(
            f"Could not read artwork for '{reindeer_name}': {error}"
        ) from error
    except UnicodeDecodeError as error:
        raise ArtworkValidationError(
            f"Artwork is not valid ASCII text: {asset_path.name}"
        ) from error

    artwork = artwork.rstrip("\n")
    _validate_artwork(artwork, asset_path)
    return artwork


def display_reindeer_artwork(
    reindeer_name: str,
    artwork_directory: Path | str | None = None,
    output: TextIO | None = None,
) -> None:
    """Print a reindeer's artwork without changing terminal styling."""

    destination = output if output is not None else sys.stdout
    print(load_reindeer_artwork(reindeer_name, artwork_directory), file=destination)
