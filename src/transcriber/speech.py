"""Speech recognition with whisper.cpp."""

import re
from pathlib import Path

from .types import Audio, Word

_SPECIAL_TOKEN = re.compile(r"^(?:\[_[^\]]*\]|<\|.*\|>)$")
_SOUND_TAG = re.compile(r"^(?:\[[^\]]*\]|\([^)]*\))$")


def parse_result(result: dict) -> list[Word]:
    """Convert whisper.cpp's full JSON output into timed words."""
    words: list[Word] = []
    for segment in result.get("transcription", []):
        if _SOUND_TAG.match(segment.get("text", "").strip()):
            continue
        segment_offsets = segment.get("offsets", {})
        word_parts: list[str] = []
        word_start = 0.0
        word_end = 0.0

        for token in segment.get("tokens", []):
            token_text = token.get("text", "")
            if _SPECIAL_TOKEN.match(token_text.strip()):
                continue
            if not token_text.strip():
                text = "".join(word_parts).strip()
                if text:
                    words.append(Word(word_start, word_end, text))
                word_parts = []
                continue
            offsets = token.get("offsets") or segment_offsets
            start = offsets.get("from", segment_offsets.get("from", 0)) / 1000
            end = offsets.get("to", segment_offsets.get("to", 0)) / 1000
            if token_text.startswith(" ") or not word_parts:
                text = "".join(word_parts).strip()
                if text:
                    words.append(Word(word_start, word_end, text))
                word_parts = []
                word_start = start
            word_end = end
            word_parts.append(token_text)

        text = "".join(word_parts).strip()
        if text:
            words.append(Word(word_start, word_end, text))
    return words


def recognise(audio: Audio, model: Path) -> list[Word]:
    """Recognise speech on the graphics card, falling back to the CPU with a warning."""
    raise NotImplementedError("issue 5")
