
import re

from patterns import (
    GPS_PATTERN,
    SK42_PATTERN,
    GPS_DMS_PATTERN,
    GSK2011_PATTERN,
    GSK2011_XYZ_PATTERN,
    MGRS_PATTERN,
)


def extract_coordinates(text):
    results = []

    patterns = {
        "GPS": GPS_PATTERN,
        "SK-42": SK42_PATTERN,
        "GPS DMS": GPS_DMS_PATTERN,
        "GSK-2011": GSK2011_PATTERN,
        "GSK-2011 XYZ": GSK2011_XYZ_PATTERN,
        "MGRS": MGRS_PATTERN,
    }

    for coordinate_type, pattern in patterns.items():
        for match in re.finditer(pattern, text, re.IGNORECASE):
            results.append({
                "type": coordinate_type,
                "coordinates": match.group()
            })

    results.sort(key=lambda item: text.find(item["coordinates"]))

    return results
