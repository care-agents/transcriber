"""Work out who is speaking."""

from collections.abc import Sequence
from dataclasses import replace

from .types import Audio, Turn, Word


def assign_speakers(words: Sequence[Word], turns: Sequence[Turn]) -> list[Word]:
    """Give each word the speaker whose turn overlaps it most, or the nearest turn."""
    if not turns:
        return [replace(word, speaker=None) for word in words]

    result = []
    for word in words:
        overlap: dict[str, float] = {}
        first_start: dict[str, float] = {}
        for turn in turns:
            amount = min(word.end, turn.end) - max(word.start, turn.start)
            if amount > 0:
                overlap[turn.speaker] = overlap.get(turn.speaker, 0.0) + amount
                if turn.speaker not in first_start or turn.start < first_start[turn.speaker]:
                    first_start[turn.speaker] = turn.start

        if overlap:
            speaker = min(overlap, key=lambda s: (-overlap[s], first_start[s]))
        else:

            def distance(turn: Turn, start: float = word.start, end: float = word.end) -> float:
                if turn.end <= start:
                    return start - turn.end
                if turn.start >= end:
                    return turn.start - end
                return 0.0

            speaker = min(turns, key=lambda t: (distance(t), t.start, t.speaker)).speaker

        result.append(replace(word, speaker=speaker))

    return result


def gpu_name() -> str | None:
    """Return "cuda" or "mps" if PyTorch can use that graphics card, otherwise None."""
    raise NotImplementedError("issue 8")


def run_pipeline(audio: Audio, device: str) -> list[Turn]:
    """Run pyannote on one device: "cuda", "mps" or "cpu"."""
    raise NotImplementedError("issue 8")


def find_turns(audio: Audio) -> list[Turn]:
    """Find who spoke when, on the graphics card if possible and otherwise the CPU."""
    raise NotImplementedError("issue 8")
