"""The `transcribe` command."""

import argparse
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


def check() -> None:
    """Print what is installed and what is missing."""
    raise NotImplementedError("issue 16")


def run(args: argparse.Namespace) -> None:
    """Transcribe the source, or show the setup check."""
    raise TranscriberError("not built yet (issues 16 and 17)")


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        run(args)
    except TranscriberError as error:
        print(f"transcribe: {error}", file=sys.stderr)
        return 1
    return 0
