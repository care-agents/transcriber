"""Give speakers their real names."""

from collections.abc import Sequence
from dataclasses import replace

from .types import Word


def name_speakers(words: Sequence[Word], names: Sequence[str]) -> list[Word]:
    """Replace speaker labels with names, or "Speaker N", by order of first speaking.

    An empty name means that speaker was skipped.
    """
    numbers: dict[str, int] = {}
    result: list[Word] = []
    for word in words:
        if word.speaker is None:
            result.append(replace(word))
            continue
        number = numbers.setdefault(word.speaker, len(numbers) + 1)
        name = names[number - 1].strip() if number <= len(names) else ""
        result.append(replace(word, speaker=name or f"Speaker {number}"))
    return result


def suggest_names(title: str, channel: str, description: str) -> list[str]:
    """Find likely speaker names in a video's details, without guessing who is who."""
    raise NotImplementedError("issue 10")


def ask_names(words: Sequence[Word], suggestions: Sequence[str]) -> list[str]:
    """Quote each speaker and ask who they are. Skipped speakers get an empty name."""
    raise NotImplementedError("issue 11")
