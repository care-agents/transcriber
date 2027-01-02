"""Group words into readable paragraphs."""

from collections.abc import Sequence

from .types import Paragraph, Word

_CLOSING_CHARACTERS = "\"'”’»)]"


def _ends_sentence(text: str) -> bool:
    """True when the text ends with `.`, `?` or `!`, followed by any closing quotes or brackets."""
    return text.rstrip(_CLOSING_CHARACTERS).endswith((".", "?", "!"))


def build_paragraphs(words: Sequence[Word], max_pause: float = 2.0) -> list[Paragraph]:
    """Start a new paragraph when the speaker changes or a pause exceeds `max_pause` seconds."""
    if not words:
        return []

    paragraphs: list[Paragraph] = []
    current: list[Word] = []

    def flush() -> None:
        if current:
            paragraphs.append(
                Paragraph(
                    start=current[0].start,
                    speaker=current[0].speaker,
                    text=" ".join(word.text for word in current),
                )
            )
            current.clear()

    for word in words:
        if current:
            previous = current[-1]
            speaker_changed = word.speaker != previous.speaker
            long_pause = word.start - previous.end > max_pause
            sentence_end = _ends_sentence(previous.text)
            too_long = len(current) >= 200
            long_enough = len(current) >= 100 and sentence_end
            if too_long or speaker_changed or long_pause or long_enough:
                flush()
        current.append(word)

    flush()
    return paragraphs
