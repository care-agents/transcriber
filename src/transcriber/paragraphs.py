"""Group words into readable paragraphs."""

from collections.abc import Sequence

from .types import Paragraph, Word


def build_paragraphs(words: Sequence[Word], max_pause: float = 2.0) -> list[Paragraph]:
    """Start a new paragraph when the speaker changes or a pause exceeds `max_pause` seconds."""
    raise NotImplementedError("issue 7")
