import pytest

from transcriber.cli import build_parser, main
from transcriber.types import SAMPLE_RATE, Audio, TranscriberError


def test_audio_duration():
    assert Audio(b"\0\0" * SAMPLE_RATE * 3).duration == 3


def test_source_and_options_are_read():
    args = build_parser().parse_args(["talk.mp4", "--names", "Anna,Ben"])
    assert (args.source, args.names) == ("talk.mp4", "Anna,Ben")


def test_errors_are_shown_without_a_traceback(monkeypatch, capsys):
    def fail(args):
        raise TranscriberError("no sound found")

    monkeypatch.setattr("transcriber.cli.run", fail)
    assert main(["--check"]) == 1
    assert capsys.readouterr().err == "transcribe: no sound found\n"


def test_a_source_is_required():
    with pytest.raises(SystemExit):
        main([])
