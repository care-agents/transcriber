"""Fetch videos and captions from YouTube. The only module that uses yt-dlp."""

from pathlib import Path

from .types import Video, Word


def video_id(link: str) -> str | None:
    """Return the video ID, or None if this is not a YouTube video link."""
    raise NotImplementedError("issue 12")


def pick_captions(info: dict, automatic: bool = False) -> dict | None:
    """Choose a caption track from yt-dlp's video details, or None if none is suitable."""
    raise NotImplementedError("issue 13")


def parse_captions(data: dict) -> list[Word]:
    """Convert a YouTube json3 caption file into timed words."""
    raise NotImplementedError("issue 14")


def fetch(link: str, folder: Path, automatic: bool = False) -> Video:
    """Download the video as an .mp4 into `folder`, with its details and captions."""
    raise NotImplementedError("issue 15")
