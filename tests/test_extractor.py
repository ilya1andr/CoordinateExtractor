
from src.extractor import extract_coordinates


def test_extract_gps():
    text = "GPS: 59.93428, 30.33510"

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "GPS"
    assert result[0]["coordinates"] == "59.93428, 30.33510"


def test_extract_sk42():
    text = "X: 6182129.2 Y: 7413520.8"

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "SK-42"


def test_extract_gps_dms():
    text = """55°45'14.5"N 37°37'21.0"E"""

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "GPS DMS"


def test_extract_gsk2011():
    text = """55°45'14.5" с.ш. 37°37'21.0" в.д. 25.7 м"""

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "GSK-2011"


def test_extract_gsk2011_xyz():
    text = "X: 6182129.2 Y: 7413520.8 Z: 25.7"

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "GSK-2011 XYZ"


def test_extract_mgrs():
    text = "38T KM 1234 5678"

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "MGRS"
    assert result[0]["coordinates"] == "38T KM 1234 5678"


def test_ignore_invalid_gps():
    text = "Invalid: 95.123, 200.456"

    result = extract_coordinates(text)

    assert result == []


def test_extract_coordinates_in_order():
    text = """
    38T KM 1234 5678
    59.93428, 30.33510
    """

    result = extract_coordinates(text)

    assert [item["type"] for item in result] == ["MGRS", "GPS"]


def test_extract_mgrs_five_digits():
    text = "37U CQ 12345 67890"

    result = extract_coordinates(text)

    assert len(result) == 1
    assert result[0]["type"] == "MGRS"
    assert result[0]["coordinates"] == "37U CQ 12345 67890"