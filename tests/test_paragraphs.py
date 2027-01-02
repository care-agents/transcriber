import pytest

from transcriber.paragraphs import build_paragraphs
from transcriber.types import Paragraph, Word


def test_empty_words():
    assert build_paragraphs([]) == []


def test_single_paragraph():
    words = [
        Word(start=0.0, end=1.0, text="Hello", speaker="Anna"),
        Word(start=1.0, end=2.0, text="world.", speaker="Anna"),
    ]
    assert build_paragraphs(words) == [Paragraph(start=0.0, speaker="Anna", text="Hello world.")]


def test_speaker_change_starts_new_paragraph():
    words = [
        Word(start=0.0, end=1.0, text="Hello", speaker="Anna"),
        Word(start=1.0, end=2.0, text="Hi.", speaker="Ben"),
    ]
    assert build_paragraphs(words) == [
        Paragraph(start=0.0, speaker="Anna", text="Hello"),
        Paragraph(start=1.0, speaker="Ben", text="Hi."),
    ]


def test_long_pause_starts_new_paragraph():
    words = [
        Word(start=0.0, end=1.0, text="Hello", speaker="Anna"),
        Word(start=3.5, end=4.0, text="again.", speaker="Anna"),
    ]
    assert build_paragraphs(words, max_pause=2.0) == [
        Paragraph(start=0.0, speaker="Anna", text="Hello"),
        Paragraph(start=3.5, speaker="Anna", text="again."),
    ]


def test_pause_equal_to_max_pause_does_not_split():
    words = [
        Word(start=0.0, end=1.0, text="Hello", speaker="Anna"),
        Word(start=3.0, end=4.0, text="again.", speaker="Anna"),
    ]
    assert build_paragraphs(words, max_pause=2.0) == [
        Paragraph(start=0.0, speaker="Anna", text="Hello again.")
    ]


def test_hundred_words_at_sentence_end_starts_new_paragraph():
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(99)
    ]
    words.append(Word(start=99.0, end=99.5, text="end.", speaker="Anna"))
    words.append(Word(start=99.5, end=100.0, text="next", speaker="Anna"))
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 2
    assert paragraphs[0].start == 0.0
    assert paragraphs[0].text.endswith("end.")
    assert paragraphs[1].start == 99.5
    assert paragraphs[1].text == "next"


def test_hundred_words_without_sentence_end_continues():
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(101)
    ]
    words[99] = Word(start=99.0, end=99.5, text="middle", speaker="Anna")
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 1
    assert len(paragraphs[0].text.split()) == 101


def test_two_hundred_words_always_starts_new_paragraph():
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(250)
    ]
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 2
    assert len(paragraphs[0].text.split()) == 200
    assert paragraphs[1].start == 200.0
    assert len(paragraphs[1].text.split()) == 50


def test_exactly_two_hundred_words_stays_in_one_paragraph():
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(200)
    ]
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 1
    assert len(paragraphs[0].text.split()) == 200


def test_closing_quote_ends_sentence_at_hundred_words():
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(99)
    ]
    words.append(Word(start=99.0, end=99.5, text='done."', speaker="Anna"))
    words.append(Word(start=99.5, end=100.0, text="next", speaker="Anna"))
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 2
    assert paragraphs[0].text.endswith('done."')
    assert paragraphs[1].text == "next"


@pytest.mark.parametrize(
    "ending",
    [
        '."',
        ".'",
        ".”",
        ".’",
        ".»",
        ".)",
        ".]",
        "?)",
        "!')",
        '."")',
    ],
)
def test_closing_characters_end_sentence(ending):
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(99)
    ]
    words.append(Word(start=99.0, end=99.5, text=f"end{ending}", speaker="Anna"))
    words.append(Word(start=99.5, end=100.0, text="next", speaker="Anna"))
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 2
    assert paragraphs[1].text == "next"


def test_closing_character_without_punctuation_does_not_end_sentence():
    words = [
        Word(start=float(i), end=float(i) + 0.5, text="word", speaker="Anna") for i in range(99)
    ]
    words.append(Word(start=99.0, end=99.5, text='end"', speaker="Anna"))
    words.append(Word(start=99.5, end=100.0, text="next", speaker="Anna"))
    paragraphs = build_paragraphs(words)
    assert len(paragraphs) == 1
