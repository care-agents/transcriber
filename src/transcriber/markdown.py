"""Write transcripts as Markdown."""

from .types import Transcript


def format_timestamp(seconds: float) -> str:
    """Format as M:SS, or H:MM:SS from one hour."""
    if seconds < 0:
        raise ValueError("timestamp must not be negative")
    total = int(seconds)
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def render(transcript: Transcript) -> str:
    """Return the whole transcript as Markdown."""
    raise NotImplementedError("issue 2")
