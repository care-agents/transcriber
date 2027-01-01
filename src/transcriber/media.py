"""Read audio from local video and audio files."""

from pathlib import Path

from .types import Audio


def load_file(path: Path) -> Audio:
    """Extract the sound from a file using ffmpeg."""
    raise NotImplementedError("issue 3")
