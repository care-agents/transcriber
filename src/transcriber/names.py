"""Give speakers their real names."""

from collections.abc import Sequence

from .types import Word


def name_speakers(words: Sequence[Word], names: Sequence[str]) -> list[Word]:
    """Replace speaker labels with names, or "Speaker N", by order of first speaking.

    An empty name means that speaker was skipped.
    """
    raise NotImplementedError("issue 9")


def suggest_names(title: str, channel: str, description: str) -> list[str]:
    """Find likely speaker names in a video's details, without guessing who is who."""
    raise NotImplementedError("issue 10")


def ask_names(words: Sequence[Word], suggestions: Sequence[str]) -> list[str]:
    """Quote each speaker and ask who they are. Skipped speakers get an empty name."""
    raise NotImplementedError("issue 11")
