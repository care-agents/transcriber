from transcriber.speakers import assign_speakers
from transcriber.types import Turn, Word


def test_assigns_most_overlapping_speaker():
    words = [Word(0.0, 2.0, "hello")]
    turns = [
        Turn(0.0, 0.5, "A"),
        Turn(0.5, 2.0, "B"),
    ]
    assert assign_speakers(words, turns) == [Word(0.0, 2.0, "hello", "B")]


def test_overlap_is_summed_across_turns_for_same_speaker():
    words = [Word(0.0, 4.0, "hello")]
    turns = [
        Turn(0.0, 1.0, "A"),
        Turn(1.0, 2.0, "B"),
        Turn(3.0, 4.0, "A"),
    ]
    assert assign_speakers(words, turns) == [Word(0.0, 4.0, "hello", "A")]


def test_tie_uses_earliest_starting_overlapping_turn():
    words = [Word(1.0, 3.0, "hello")]
    turns = [
        Turn(2.0, 3.0, "B"),
        Turn(1.0, 2.0, "A"),
    ]
    assert assign_speakers(words, turns) == [Word(1.0, 3.0, "hello", "A")]


def test_no_overlap_uses_nearest_turn():
    words = [Word(5.0, 6.0, "hello"), Word(0.0, 1.0, "bye")]
    turns = [
        Turn(2.0, 3.0, "A"),
        Turn(7.0, 8.0, "B"),
    ]
    assert assign_speakers(words, turns) == [
        Word(5.0, 6.0, "hello", "B"),
        Word(0.0, 1.0, "bye", "A"),
    ]


def test_no_turns_leaves_speaker_none():
    words = [Word(0.0, 1.0, "hi", "X")]
    assert assign_speakers(words, []) == [Word(0.0, 1.0, "hi", None)]


def test_preserves_order_and_does_not_modify_input():
    words = [Word(0.0, 1.0, "a"), Word(1.0, 2.0, "b")]
    turns = [Turn(0.0, 2.0, "A")]
    result = assign_speakers(words, turns)
    assert [w.text for w in result] == ["a", "b"]
    assert result[0] == Word(0.0, 1.0, "a", "A")
    assert words[0].speaker is None
