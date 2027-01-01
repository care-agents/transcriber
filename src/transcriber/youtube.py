"""Fetch videos and captions from YouTube. The only module that uses yt-dlp."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .types import Video, Word

_ID = re.compile(r"[A-Za-z0-9_-]{11}")
_HOSTS = {"youtube.com", "youtube-nocookie.com", "youtu.be"}
_PREFIXES = ("www.", "m.", "music.", "")


def _valid_id(value: str | None) -> str | None:
    if value is not None and _ID.fullmatch(value):
        return value
    return None


def video_id(link: str) -> str | None:
    """Return the video ID, or None if this is not a YouTube video link."""
    try:
        if not isinstance(link, str):
            return None
        value = link.strip()
        if not value:
            return None
        parsed = urlsplit(value)
        if parsed.scheme:
            if parsed.scheme not in ("http", "https"):
                return None
        elif value.startswith("//"):
            parsed = urlsplit("https:" + value)
        else:
            parsed = urlsplit("https://" + value)
        host = parsed.hostname or ""
        domain = next(
            (host[len(prefix) :] for prefix in _PREFIXES if host.startswith(prefix)),
            None,
        )
        if domain not in _HOSTS:
            return None
        segments = [part for part in parsed.path.split("/") if part]
        if len(segments) == 1 and segments[0] == "watch":
            query = parse_qs(parsed.query)
            values = query.get("v")
            if not values or len(values) != 1:
                return None
            return _valid_id(values[0])
        if domain == "youtu.be":
            if len(segments) != 1:
                return None
            return _valid_id(segments[0])
        if len(segments) == 2 and segments[0] in ("shorts", "embed", "live"):
            return _valid_id(segments[1])
        return None
    except (TypeError, ValueError, AttributeError):
        return None


def pick_captions(info: dict, automatic: bool = False) -> dict | None:
    """Choose a caption track from yt-dlp's video details, or None if none is suitable."""
    raise NotImplementedError("issue 13")


def parse_captions(data: dict) -> list[Word]:
    """Convert a YouTube json3 caption file into timed words."""
    raise NotImplementedError("issue 14")


def fetch(link: str, folder: Path, automatic: bool = False) -> Video:
    """Download the video as an .mp4 into `folder`, with its details and captions."""
    raise NotImplementedError("issue 15")
