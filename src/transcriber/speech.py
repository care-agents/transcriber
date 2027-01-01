"""Speech recognition with whisper.cpp."""

from pathlib import Path

from .types import Audio, Word


def parse_result(result: dict) -> list[Word]:
    """Convert whisper.cpp's full JSON output into timed words."""
    raise NotImplementedError("issue 4")


def recognise(audio: Audio, model: Path) -> list[Word]:
    """Recognise speech on the graphics card, falling back to the CPU with a warning."""
    raise NotImplementedError("issue 5")
