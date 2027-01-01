from transcriber.speech import parse_result
from transcriber.types import Word


def test_parse_result_from_issue_example():
    result = {
        "transcription": [
            {
                "text": " Hello there.",
                "offsets": {"from": 0, "to": 1200},
                "tokens": [
                    {"text": "[_BEG_]", "offsets": {"from": 0, "to": 0}},
                    {"text": " Hel", "offsets": {"from": 0, "to": 300}},
                    {"text": "lo", "offsets": {"from": 300, "to": 500}},
                    {"text": " there", "offsets": {"from": 500, "to": 1100}},
                    {"text": ".", "offsets": {"from": 1100, "to": 1200}},
                ],
            }
        ]
    }
    assert parse_result(result) == [Word(0.0, 0.5, "Hello"), Word(0.5, 1.2, "there.")]


def test_no_segments_gives_empty_list():
    assert parse_result({}) == []
    assert parse_result({"transcription": []}) == []


def test_special_tokens_are_dropped():
    result = {
        "transcription": [
            {
                "text": " Hi",
                "offsets": {"from": 0, "to": 500},
                "tokens": [
                    {"text": "[_BEG_]", "offsets": {"from": 0, "to": 0}},
                    {"text": " Hi", "offsets": {"from": 100, "to": 400}},
                    {"text": "[_TT_150]", "offsets": {"from": 400, "to": 400}},
                    {"text": "<|endoftext|>", "offsets": {"from": 400, "to": 400}},
                ],
            }
        ]
    }
    assert parse_result(result) == [Word(0.1, 0.4, "Hi")]


def test_sound_tag_segments_are_dropped():
    result = {
        "transcription": [
            {
                "text": "[BLANK_AUDIO]",
                "offsets": {"from": 0, "to": 1000},
                "tokens": [{"text": "[BLANK_AUDIO]", "offsets": {"from": 0, "to": 1000}}],
            },
            {
                "text": " (music) ",
                "offsets": {"from": 1000, "to": 2000},
                "tokens": [{"text": " (music)", "offsets": {"from": 1000, "to": 2000}}],
            },
            {
                "text": " Hello",
                "offsets": {"from": 2000, "to": 3000},
                "tokens": [{"text": " Hello", "offsets": {"from": 2000, "to": 3000}}],
            },
        ]
    }
    assert parse_result(result) == [Word(2.0, 3.0, "Hello")]


def test_token_without_offsets_uses_segment_offsets():
    result = {
        "transcription": [
            {
                "text": " Word",
                "offsets": {"from": 1000, "to": 2000},
                "tokens": [{"text": " Word"}],
            }
        ]
    }
    assert parse_result(result) == [Word(1.0, 2.0, "Word")]


def test_new_segment_always_begins_a_new_word():
    result = {
        "transcription": [
            {
                "text": " One",
                "offsets": {"from": 0, "to": 500},
                "tokens": [
                    {"text": " One", "offsets": {"from": 0, "to": 300}},
                    {"text": "s", "offsets": {"from": 300, "to": 500}},
                ],
            },
            {
                "text": "Two",
                "offsets": {"from": 500, "to": 1000},
                "tokens": [{"text": "Two", "offsets": {"from": 500, "to": 1000}}],
            },
        ]
    }
    assert parse_result(result) == [Word(0.0, 0.5, "Ones"), Word(0.5, 1.0, "Two")]


def test_empty_words_are_dropped():
    result = {
        "transcription": [
            {
                "text": "   ",
                "offsets": {"from": 0, "to": 1000},
                "tokens": [
                    {"text": " ", "offsets": {"from": 0, "to": 500}},
                    {"text": "[_BEG_]", "offsets": {"from": 500, "to": 500}},
                ],
            }
        ]
    }
    assert parse_result(result) == []


def test_space_only_token_ends_current_word():
    result = {
        "transcription": [
            {
                "text": " foo bar",
                "offsets": {"from": 0, "to": 1000},
                "tokens": [
                    {"text": " foo", "offsets": {"from": 0, "to": 400}},
                    {"text": " ", "offsets": {"from": 400, "to": 500}},
                    {"text": "bar", "offsets": {"from": 500, "to": 1000}},
                ],
            }
        ]
    }
    assert parse_result(result) == [Word(0.0, 0.4, "foo"), Word(0.5, 1.0, "bar")]
