"""The `transcribe` command."""

import argparse
import importlib.util
import shutil
import sys
from collections.abc import Sequence
from pathlib import Path

from .types import TranscriberError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="transcribe", description="Turn speech into a Markdown transcript with speakers."
    )
    what = parser.add_mutually_exclusive_group(required=True)
    what.add_argument("source", nargs="?", help="local video or audio file, or a YouTube link")
    what.add_argument("--check", action="store_true", help="show what is installed and missing")
    parser.add_argument("--title", help="title for the transcript")
    parser.add_argument("--names", help="speaker names in order of first speaking, comma separated")
    parser.add_argument("--model", type=Path, help="whisper.cpp model file")
    parser.add_argument("-o", "--output", type=Path, help="Markdown file to write")
    parser.add_argument(
        "--auto-captions", action="store_true", help="accept YouTube's automatic captions"
    )
    parser.add_argument(
        "--keep-video", action="store_true", help="keep the .mp4 downloaded from YouTube"
    )
    return parser


def _has_module(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except ModuleNotFoundError:
        return False


def check() -> None:
    """Print what is installed and what is missing."""
    tools = [
        ("ffmpeg", shutil.which("ffmpeg") is not None, "extracting sound from files"),
        ("whisper-cli", shutil.which("whisper-cli") is not None, "speech recognition"),
        ("deno", shutil.which("deno") is not None, "YouTube downloads"),
        ("yt-dlp", _has_module("yt_dlp"), "downloading YouTube videos"),
        ("pyannote.audio", _has_module("pyannote.audio"), "identifying speakers"),
    ]
    for name, found, purpose in tools:
        if found:
            print(f"{name}: found")
        else:
            print(f"{name}: missing ({purpose})")


def run(args: argparse.Namespace) -> None:
    """Transcribe the source, or show the setup check."""
    if args.check:
        check()
        return
    raise TranscriberError("not built yet (issues 16 and 17)")


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        run(args)
    except TranscriberError as error:
        print(f"transcribe: {error}", file=sys.stderr)
        return 1
    return 0
