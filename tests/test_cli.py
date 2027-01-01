from transcriber import cli
from transcriber.cli import main


def test_check_all_found(monkeypatch, capsys):
    monkeypatch.setattr(cli.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(cli.importlib.util, "find_spec", lambda name: object())
    assert main(["--check"]) == 0
    assert capsys.readouterr().out == (
        "ffmpeg: found\nwhisper-cli: found\ndeno: found\nyt-dlp: found\npyannote.audio: found\n"
    )


def test_check_reports_missing(monkeypatch, capsys):
    monkeypatch.setattr(cli.shutil, "which", lambda name: None)
    monkeypatch.setattr(cli.importlib.util, "find_spec", lambda name: None)
    assert main(["--check"]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert len(lines) == 5
    for name, line in zip(["ffmpeg", "whisper-cli", "deno", "yt-dlp", "pyannote.audio"], lines):
        assert line.startswith(f"{name}: missing (")
        assert line.endswith(")")


def test_check_missing_parent_module_is_missing(monkeypatch, capsys):
    monkeypatch.setattr(cli.shutil, "which", lambda name: f"/bin/{name}")

    def find_spec(name):
        if name == "pyannote.audio":
            raise ModuleNotFoundError("No module named 'pyannote'", name="pyannote")
        return object()

    monkeypatch.setattr(cli.importlib.util, "find_spec", find_spec)
    assert main(["--check"]) == 0
    out = capsys.readouterr().out
    assert "pyannote.audio: missing (identifying speakers)\n" in out
    assert "yt-dlp: found\n" in out


def test_check_only_asks_for_specs(monkeypatch, capsys):
    asked = []
    monkeypatch.setattr(cli.shutil, "which", lambda name: None)

    def find_spec(name):
        asked.append(name)
        raise ModuleNotFoundError(name=name)

    monkeypatch.setattr(cli.importlib.util, "find_spec", find_spec)
    assert cli.check() is None
    assert asked == ["yt_dlp", "pyannote.audio"]
