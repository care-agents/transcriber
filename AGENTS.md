# Instructions for agents

- Do only what the issue asks. Change only the module it names, and its tests in `tests/test_<module>.py`.
- Keep the function signatures and `types.py` as they are. If one seems wrong, stop and say so.
- Must work on Linux, Windows and macOS.
- Tests use no network, graphics card or real model.
- Import optional packages (`pyannote.audio`, `yt_dlp`) inside the function that uses them.
- Remove temporary files even when something fails.
- Only `youtube.py` may use yt-dlp.
- Before finishing: `ruff check . && ruff format --check . && pytest`
