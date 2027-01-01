import pytest

from transcriber import media
from transcriber.types import SAMPLE_RATE, TranscriberError


class Result:
    def __init__(self, stdout=b"", stderr=b"", returncode=0):
        self.stdout = stdout
        self.stderr = stderr
        self.returncode = returncode


def test_missing_file_names_it(tmp_path):
    with pytest.raises(TranscriberError, match="talk.mp4"):
        media.load_file(tmp_path / "talk.mp4")


def test_missing_ffmpeg_mentions_it(monkeypatch, tmp_path):
    path = tmp_path / "talk.mp4"
    path.write_bytes(b"x")
    monkeypatch.setattr("transcriber.media.shutil.which", lambda name: None)
    with pytest.raises(TranscriberError, match="ffmpeg"):
        media.load_file(path)


def test_extracts_raw_pcm(monkeypatch, tmp_path):
    path = tmp_path / "Interview: Anna.mp4"
    path.write_bytes(b"x")
    pcm = b"\x01\x02" * 10
    seen = {}

    def run(args, **kwargs):
        seen["args"] = args
        seen["kwargs"] = kwargs
        return Result(stdout=pcm)

    monkeypatch.setattr("transcriber.media.shutil.which", lambda name: "/bin/ffmpeg")
    monkeypatch.setattr("transcriber.media.subprocess.run", run)
    audio = media.load_file(path)
    assert audio.pcm == pcm
    args = seen["args"]
    assert isinstance(args, list)
    assert args[0] == "/bin/ffmpeg"
    assert "-nostdin" in args
    assert "-v" in args
    assert args[args.index("-v") + 1] == "error"
    assert str(path.absolute()) in args
    assert str(SAMPLE_RATE) in args
    assert "s16le" in args
    assert args[-1] == "-"
    assert not seen["kwargs"].get("shell", False)


def test_empty_output_is_no_sound(monkeypatch, tmp_path):
    path = tmp_path / "talk.mp4"
    path.write_bytes(b"x")
    monkeypatch.setattr("transcriber.media.shutil.which", lambda name: "/bin/ffmpeg")
    monkeypatch.setattr(
        "transcriber.media.subprocess.run", lambda args, **kwargs: Result(stdout=b"")
    )
    with pytest.raises(TranscriberError, match="no sound"):
        media.load_file(path)


@pytest.mark.parametrize(
    "stderr",
    [b"Stream map '0:a' matches no streams.", b"Output file does not contain any stream"],
)
def test_ffmpeg_no_audio_stream_is_no_sound(monkeypatch, tmp_path, stderr):
    path = tmp_path / "talk.mp4"
    path.write_bytes(b"x")
    monkeypatch.setattr("transcriber.media.shutil.which", lambda name: "/bin/ffmpeg")
    monkeypatch.setattr(
        "transcriber.media.subprocess.run",
        lambda args, **kwargs: Result(stderr=stderr, returncode=1),
    )
    with pytest.raises(TranscriberError, match="no sound"):
        media.load_file(path)


def test_ffmpeg_failure_names_file(monkeypatch, tmp_path):
    path = tmp_path / "talk.mp4"
    path.write_bytes(b"x")
    monkeypatch.setattr("transcriber.media.shutil.which", lambda name: "/bin/ffmpeg")
    monkeypatch.setattr(
        "transcriber.media.subprocess.run",
        lambda args, **kwargs: Result(stderr=b"bad input", returncode=1),
    )
    with pytest.raises(TranscriberError, match="talk.mp4"):
        media.load_file(path)
