from transcriber.names import name_speakers, suggest_names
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


def test_suggests_names_from_title():
    assert suggest_names("Rust in 2026 with Anna Smith and Ben Jones", "", "") == [
        "Anna Smith",
        "Ben Jones",
    ]


def test_with_must_be_lower_case():
    assert suggest_names("Cooking With Fresh Herbs", "", "") == []


def test_cues_and_multiple_names():
    title = "Interview With Anna Smith, Ben Jones & Zoë O'Brien-Hall\nGuests: Cara Lee and Dan Fox"
    assert suggest_names(title, "", "") == [
        "Anna Smith",
        "Ben Jones",
        "Zoë O'Brien-Hall",
        "Cara Lee",
        "Dan Fox",
    ]


def test_cues_ignore_case_and_allow_punctuation():
    for cue in ("Guest.", "GUESTS:", "host", "Hosts:", "hosted by", "Ft.", "FEAT:", "featuring"):
        assert suggest_names(f"{cue} Anna Smith", "", "") == ["Anna Smith"], cue


def test_description_names_come_after_title_and_duplicates_are_removed():
    assert suggest_names(
        "A talk with Anna Smith",
        "",
        "Hosted by anna smith\nFeaturing Ben Jones and ANNA SMITH",
    ) == ["Anna Smith", "Ben Jones"]


def test_channel_is_last_and_must_be_exactly_two_word_name():
    assert suggest_names("", "Ben Jones", "") == ["Ben Jones"]
    assert suggest_names("with Anna Smith", "Anna Smith", "") == ["Anna Smith"]
    assert suggest_names("", "Anna Smith Talks", "with Cara Lee") == ["Cara Lee"]
    assert suggest_names("", "Anna", "") == []


def test_three_word_names_and_non_names():
    assert suggest_names("with Anna Marie Smith", "", "") == ["Anna Marie Smith"]
    assert suggest_names("with Anna", "", "") == []
    assert suggest_names("with Anna Smith Ben Jones", "", "") == []
    assert suggest_names("Anna Smith and Ben Jones", "", "") == []
