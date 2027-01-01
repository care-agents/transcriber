"""Data passed between modules. All times are seconds from the start of the audio."""

from dataclasses import dataclass
from pathlib import Path

SAMPLE_RATE = 16_000


class TranscriberError(Exception):
    """A problem to show the user as a plain message, without a traceback."""


@dataclass(frozen=True)
class Audio:
    """Mono, 16-bit little-endian PCM at SAMPLE_RATE, held in memory."""

    pcm: bytes

    @property
    def duration(self) -> float:
        return len(self.pcm) / 2 / SAMPLE_RATE


@dataclass(frozen=True)
class Word:
    start: float
    end: float
    text: str
    speaker: str | None = None


@dataclass(frozen=True)
class Video:
    """A downloaded YouTube video. `captions` is None if speech recognition is needed."""

    link: str
    title: str
    channel: str
    description: str
    path: Path
    captions: tuple[Word, ...] | None = None


@dataclass(frozen=True)
class Turn:
    """A stretch of time in which one person speaks."""

    start: float
    end: float
    speaker: str


@dataclass(frozen=True)
class Paragraph:
    start: float
    speaker: str | None
    text: str


@dataclass(frozen=True)
class Transcript:
    title: str
    source: str
    paragraphs: tuple[Paragraph, ...]
