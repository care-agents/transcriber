"""Write transcripts as Markdown."""

from .types import Transcript


def format_timestamp(seconds: float) -> str:
    """Format as M:SS, or H:MM:SS from one hour."""
    raise NotImplementedError("issue 1")


def render(transcript: Transcript) -> str:
    """Return the whole transcript as Markdown."""
    raise NotImplementedError("issue 2")
