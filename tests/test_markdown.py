import pytest

from transcriber.markdown import format_timestamp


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
