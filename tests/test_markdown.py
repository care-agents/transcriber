import pytest

from transcriber.markdown import format_timestamp, render
from transcriber.types import Paragraph, Transcript


@pytest.mark.parametrize(
    ("seconds", "expected"),
    [
        (0, "0:00"),
        (5, "0:05"),
        (59.9, "0:59"),
        (60, "1:00"),
        (600, "10:00"),
        (3599.99, "59:59"),
        (3600, "1:00:00"),
        (3723, "1:02:03"),
        (3661.9, "1:01:01"),
    ],
)
def test_format_timestamp(seconds, expected):
    assert format_timestamp(seconds) == expected


def test_negative_timestamp_is_rejected():
    with pytest.raises(ValueError):
        format_timestamp(-1)


def test_render():
    transcript = Transcript(
        title="My talk",
        source="talk.mp4",
        paragraphs=(
            Paragraph(start=0, speaker="Anna", text="Hello there."),
            Paragraph(start=3723, speaker="Ben", text="Hi Anna."),
        ),
    )
    assert render(transcript) == (
        "# My talk\n"
        "\n"
        "Source: talk.mp4\n"
        "\n"
        "**Anna** [0:00]\n"
        "\n"
        "Hello there.\n"
        "\n"
        "**Ben** [1:02:03]\n"
        "\n"
        "Hi Anna.\n"
    )


def test_render_paragraph_without_speaker():
    transcript = Transcript(
        title="My talk",
        source="talk.mp4",
        paragraphs=(Paragraph(start=5, speaker=None, text="Hi."),),
    )
    assert render(transcript) == "# My talk\n\nSource: talk.mp4\n\n[0:05]\n\nHi.\n"


def test_render_without_paragraphs():
    transcript = Transcript(title="My talk", source="talk.mp4", paragraphs=())
    assert render(transcript) == "# My talk\n\nSource: talk.mp4\n"
