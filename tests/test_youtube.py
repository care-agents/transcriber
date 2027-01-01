import pytest

from transcriber.types import Word
from transcriber.youtube import parse_captions, pick_captions, video_id

VIDEO_ID = "dQw4w9WgXcQ"


@pytest.mark.parametrize(
    "link",
    [
        f"https://www.youtube.com/watch?v={VIDEO_ID}",
        f"http://youtube.com/watch?v={VIDEO_ID}",
        f"https://m.youtube.com/watch?v={VIDEO_ID}",
        f"https://music.youtube.com/watch?v={VIDEO_ID}",
        f"https://youtube-nocookie.com/watch?v={VIDEO_ID}",
        f"https://www.youtube-nocookie.com/watch?v={VIDEO_ID}",
        f"https://youtube.com/watch?v={VIDEO_ID}&t=42",
        f"https://youtube.com/watch?t=42&v={VIDEO_ID}",
        f"https://youtu.be/{VIDEO_ID}",
        f"https://www.youtu.be/{VIDEO_ID}",
        f"https://youtube.com/shorts/{VIDEO_ID}",
        f"https://www.youtube.com/shorts/{VIDEO_ID}",
        f"https://www.youtube.com/embed/{VIDEO_ID}",
        f"https://www.youtube.com/live/{VIDEO_ID}",
        f"youtube.com/watch?v={VIDEO_ID}",
        f"www.youtube.com/watch?v={VIDEO_ID}",
        f"youtu.be/{VIDEO_ID}",
        f"youtube.com/shorts/{VIDEO_ID}",
        "https://youtu.be/abc-_123XYZ",
    ],
)
def test_video_links(link):
    assert video_id(link) == (VIDEO_ID if VIDEO_ID in link else "abc-_123XYZ")


@pytest.mark.parametrize(
    "link",
    [
        "",
        "   ",
        VIDEO_ID,
        "notyoutube.com/watch?v=dQw4w9WgXcQ",
        "https://youtube.com.example.org/watch?v=dQw4w9WgXcQ",
        "https://notyoutube.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/playlist?list=PL1234567890",
        "https://www.youtube.com/channel/UC1234567890",
        "https://www.youtube.com/@someone",
        "https://www.youtube.com/watch?v=short",
        "https://www.youtube.com/watch?v=dQw4w9WgXcQextra",
        "https://www.youtube.com/watch?v=dQw4w9WgXc!",
        "https://www.youtube.com/watch",
        "https://www.youtube.com/watch?t=42",
        "https://www.youtube.com/shorts/dQw4w9WgXcQ/extra",
        "https://www.youtube.com/embed/",
        "https://youtu.be/",
        "https://youtu.be/dQw4w9WgXcQ/extra",
        "https://example.com/watch?v=dQw4w9WgXcQ",
        "ftp://youtube.com/watch?v=dQw4w9WgXcQ",
        "video.mp4",
        "youtube.com/watch?v=dQw4w9WgXcQ.mp4",
        "https://www.youtubee.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ&v=abcdefghijk",
    ],
)
def test_not_video_links(link):
    assert video_id(link) is None


def test_never_raises():
    for value in [None, 123, "https://[invalid", "://", "youtube.com/watch?v=%%%"]:
        assert video_id(value) is None


def _track(ext="json3", url="https://example.test/captions"):
    return [{"ext": "vtt", "url": "https://example.test/vtt"}, {"ext": ext, "url": url}]


def test_pick_captions_exact_language():
    entry = _track()[1]
    info = {"language": "en", "subtitles": {"en": _track(), "en-GB": _track("json3", "x")}}
    assert pick_captions(info) == entry


def test_pick_captions_prefers_exact_over_base():
    exact = _track("json3", "https://example.test/exact")[1]
    info = {
        "language": "en",
        "subtitles": {
            "en-GB": _track("json3", "https://example.test/base"),
            "en": _track("json3", "https://example.test/exact"),
        },
    }
    assert pick_captions(info) == exact


def test_pick_captions_matches_base_before_dash():
    entry = _track("json3", "https://example.test/gb")[1]
    info = {
        "language": "en",
        "subtitles": {"fr": _track(), "en-GB": _track("json3", "https://example.test/gb")},
    }
    assert pick_captions(info) == entry


def test_pick_captions_language_from_orig_key():
    entry = _track("json3", "https://example.test/fr")[1]
    info = {
        "automatic_captions": {"fr-orig": _track(), "fr": _track()},
        "subtitles": {"fr": _track("json3", "https://example.test/fr")},
    }
    assert pick_captions(info) == entry


def test_pick_captions_skips_missing_json3_and_tlang():
    good = _track("json3", "https://example.test/good")[1]
    info = {
        "language": "en",
        "subtitles": {
            "en": [{"ext": "vtt", "url": "https://example.test/vtt"}],
            "en-GB": _track("json3", "https://example.test/a?tlang=fr"),
            "en-US": _track("json3", "https://example.test/good"),
        },
    }
    assert pick_captions(info) == good


def test_pick_captions_unknown_language_single_written():
    entry = _track("json3", "https://example.test/only")[1]
    info = {"subtitles": {"de": _track("json3", "https://example.test/only")}}
    assert pick_captions(info) == entry


def test_pick_captions_unknown_language_multiple_written():
    info = {"subtitles": {"de": _track(), "fr": _track()}}
    assert pick_captions(info) is None


def test_pick_captions_unknown_language_skips_bad_single():
    info = {"subtitles": {"de": _track("json3", "https://example.test/a?tlang=en")}}
    assert pick_captions(info) is None


def test_pick_captions_unknown_language_no_written():
    assert pick_captions({}) is None
    assert pick_captions({"subtitles": None, "automatic_captions": None}) is None


def test_pick_captions_automatic_opt_in():
    orig = _track("json3", "https://example.test/orig")[1]
    info = {
        "language": "en",
        "automatic_captions": {
            "en": _track("json3", "https://example.test/plain"),
            "en-orig": _track("json3", "https://example.test/orig"),
        },
    }
    assert pick_captions(info) is None
    assert pick_captions(info, automatic=True) == orig


def test_pick_captions_automatic_falls_back_to_language():
    plain = _track("json3", "https://example.test/plain")[1]
    info = {
        "language": "en",
        "automatic_captions": {"en": _track("json3", "https://example.test/plain")},
    }
    assert pick_captions(info, automatic=True) == plain


def test_pick_captions_written_beats_automatic():
    written = _track("json3", "https://example.test/written")[1]
    info = {
        "language": "en",
        "subtitles": {"en": _track("json3", "https://example.test/written")},
        "automatic_captions": {"en-orig": _track()},
    }
    assert pick_captions(info, automatic=True) == written


def test_pick_captions_automatic_skips_tlang_and_missing():
    info = {
        "language": "en",
        "automatic_captions": {
            "en-orig": _track("json3", "https://example.test/a?tlang=de"),
            "en": [{"ext": "vtt", "url": "https://example.test/vtt"}],
        },
    }
    assert pick_captions(info, automatic=True) is None


def test_pick_captions_automatic_region_matches_base_orig():
    orig = _track("json3", "https://example.test/orig")[1]
    info = {
        "language": "en-US",
        "automatic_captions": {
            "fr-orig": _track("json3", "https://example.test/fr"),
            "en-orig": _track("json3", "https://example.test/orig"),
            "en": _track("json3", "https://example.test/plain"),
        },
    }
    assert pick_captions(info, automatic=True) == orig


def test_pick_captions_automatic_region_matches_base_language():
    plain = _track("json3", "https://example.test/plain")[1]
    info = {
        "language": "en-US",
        "automatic_captions": {"en": _track("json3", "https://example.test/plain")},
    }
    assert pick_captions(info, automatic=True) == plain


def test_pick_captions_automatic_region_prefers_exact_language_over_base():
    exact = _track("json3", "https://example.test/exact")[1]
    info = {
        "language": "en-US",
        "automatic_captions": {
            "en-GB": _track("json3", "https://example.test/base"),
            "en-US": _track("json3", "https://example.test/exact"),
        },
    }
    assert pick_captions(info, automatic=True) == exact


def _event(start, duration, *segs, **extra):
    return {
        "tStartMs": start,
        "dDurationMs": duration,
        "segs": [seg if isinstance(seg, dict) else {"utf8": seg} for seg in segs],
        **extra,
    }


def test_parse_captions_issue_example():
    data = {
        "events": [
            _event(1000, 2000, "Hello there"),
            _event(4000, 3000, "so", {"utf8": " today", "tOffsetMs": 400}),
            _event(5000, 2000, "\n", aAppend=1),
        ]
    }
    assert parse_captions(data) == [
        Word(1.0, 2.0, "Hello"),
        Word(2.0, 3.0, "there"),
        Word(4.0, 4.4, "so"),
        Word(4.4, 7.0, "today"),
    ]


def test_parse_captions_line_break_segment_does_not_truncate_word():
    data = {
        "events": [
            _event(
                4000,
                3000,
                "so",
                {"utf8": " today", "tOffsetMs": 400},
                "\n",
            )
        ]
    }
    assert parse_captions(data) == [
        Word(4.0, 4.4, "so"),
        Word(4.4, 7.0, "today"),
    ]


def test_parse_captions_multiline_event_with_break_segments():
    data = {
        "events": [
            _event(
                6000,
                3000,
                "Oh ",
                {"utf8": "hi", "tOffsetMs": 150},
                "\n",
                {"utf8": "Mark", "tOffsetMs": 900},
                "\n",
            )
        ]
    }
    assert parse_captions(data) == [
        Word(6.0, 6.15, "Oh"),
        Word(6.15, 6.9, "hi"),
        Word(6.9, 9.0, "Mark"),
    ]


def test_parse_captions_skips_events_without_segs_and_aAppend():
    data = {
        "events": [
            {"tStartMs": 0, "dDurationMs": 1000},
            _event(1000, 1000, "hello", aAppend=1),
            _event(2000, 1000, "world"),
        ]
    }
    assert parse_captions(data) == [Word(2.0, 3.0, "world")]


def test_parse_captions_event_ends_at_next_kept_event():
    data = {
        "events": [
            _event(1000, 5000, "first"),
            _event(1500, 1000, "next", aAppend=1),
            _event(3000, 1000, "second"),
        ]
    }
    assert parse_captions(data) == [
        Word(1.0, 3.0, "first"),
        Word(3.0, 4.0, "second"),
    ]


def test_parse_captions_removes_sound_tags_and_symbols():
    data = {"events": [_event(0, 3000, "[Music]♪ hello >> there [door slams] (laughs)")]}
    assert parse_captions(data) == [
        Word(0.0, 1.0, "hello"),
        Word(1.0, 2.0, "there"),
        Word(2.0, 3.0, "(laughs)"),
    ]


def test_parse_captions_removes_tags_before_dividing_time():
    data = {"events": [_event(0, 2000, "[Music] hello world")]}
    assert parse_captions(data) == [
        Word(0.0, 1.0, "hello"),
        Word(1.0, 2.0, "world"),
    ]


def test_parse_captions_splits_on_newlines_and_repeated_spaces():
    data = {"events": [_event(0, 4000, "one\n  two   three")]}
    assert parse_captions(data) == [
        Word(0.0, 4 / 3, "one"),
        Word(4 / 3, 8 / 3, "two"),
        Word(8 / 3, 4.0, "three"),
    ]


def test_parse_captions_tag_only_segment_does_not_truncate_previous():
    data = {
        "events": [
            _event(
                0,
                2000,
                "hello",
                {"utf8": "[Music]", "tOffsetMs": 500},
                {"utf8": "world", "tOffsetMs": 1000},
            )
        ]
    }
    assert parse_captions(data) == [
        Word(0.0, 1.0, "hello"),
        Word(1.0, 2.0, "world"),
    ]


def test_parse_captions_no_events():
    assert parse_captions({}) == []
    assert parse_captions({"events": []}) == []
