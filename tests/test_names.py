from transcriber.names import name_speakers
from transcriber.types import Word


def test_names_speakers_by_order_of_first_speaking():
    words = [
        Word(0, 1, "hi", "B"),
        Word(1, 2, "yo", "A"),
        Word(2, 3, "again", "B"),
    ]
    assert name_speakers(words, [" Anna ", "Ben"]) == [
        Word(0, 1, "hi", "Anna"),
        Word(1, 2, "yo", "Ben"),
        Word(2, 3, "again", "Anna"),
    ]


def test_missing_blank_and_extra_names():
    words = [
        Word(0, 1, "one", "X"),
        Word(1, 2, "two", "Y"),
        Word(2, 3, "three", "Z"),
        Word(3, 4, "four", "X"),
    ]
    assert name_speakers(words, ["  ", "Ben", "Cara", "Dan"]) == [
        Word(0, 1, "one", "Speaker 1"),
        Word(1, 2, "two", "Ben"),
        Word(2, 3, "three", "Cara"),
        Word(3, 4, "four", "Speaker 1"),
    ]

    assert name_speakers(words, ["Anna"]) == [
        Word(0, 1, "one", "Anna"),
        Word(1, 2, "two", "Speaker 2"),
        Word(2, 3, "three", "Speaker 3"),
        Word(3, 4, "four", "Anna"),
    ]


def test_words_without_speaker_keep_none_and_do_not_count():
    words = [
        Word(0, 1, "intro", None),
        Word(1, 2, "hi", "B"),
        Word(2, 3, "aside", None),
        Word(3, 4, "yo", "A"),
    ]
    assert name_speakers(words, ["Anna", "Ben"]) == [
        Word(0, 1, "intro", None),
        Word(1, 2, "hi", "Anna"),
        Word(2, 3, "aside", None),
        Word(3, 4, "yo", "Ben"),
    ]


def test_returns_new_words_and_leaves_input_unchanged():
    word = Word(0, 1, "hi", "A")
    result = name_speakers([word], ["Anna"])
    assert result == [Word(0, 1, "hi", "Anna")]
    assert result[0] is not word
    assert word.speaker == "A"
