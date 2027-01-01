"""Work out who is speaking."""

from collections.abc import Sequence

from .types import Audio, Turn, Word


def assign_speakers(words: Sequence[Word], turns: Sequence[Turn]) -> list[Word]:
    """Give each word the speaker whose turn overlaps it most, or the nearest turn."""
    raise NotImplementedError("issue 6")


def gpu_name() -> str | None:
    """Return "cuda" or "mps" if PyTorch can use that graphics card, otherwise None."""
    raise NotImplementedError("issue 8")


def run_pipeline(audio: Audio, device: str) -> list[Turn]:
    """Run pyannote on one device: "cuda", "mps" or "cpu"."""
    raise NotImplementedError("issue 8")


def find_turns(audio: Audio) -> list[Turn]:
    """Find who spoke when, on the graphics card if possible and otherwise the CPU."""
    raise NotImplementedError("issue 8")
