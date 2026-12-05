
from src.extractor import extract_coordinates


def test_extract_gps():
    text = "Coordinates: 59.93428, 30.33510"

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "GPS"
    assert result[0]["coordinates"] == "59.93428, 30.33510"


def test_ignore_invalid_gps():
    text = "Invalid: 95.123, 200.456"

    result = extract_coordinates(text)

    assert len(result) == 0
