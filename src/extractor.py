
import re

from .patterns import (
    GPS_PATTERN,
    SK42_PATTERN,
    GPS_DMS_PATTERN,
    GSK2011_PATTERN,
    GSK2011_XYZ_PATTERN,
    MGRS_PATTERN,
)


PATTERNS = [
    ("GSK-2011 XYZ", GSK2011_XYZ_PATTERN),
    ("GPS DMS", GPS_DMS_PATTERN),
    ("GSK-2011", GSK2011_PATTERN),
    ("SK-42", SK42_PATTERN),
    ("GPS", GPS_PATTERN),
    ("MGRS", MGRS_PATTERN),
]


def extract_coordinates(text):
    matches = []

    for priority, (coordinate_type, pattern) in enumerate(PATTERNS):
        for match in re.finditer(pattern, text, re.IGNORECASE):
            matches.append({
                "type": coordinate_type,
                "coordinates": match.group(),
                "start": match.start(),
                "end": match.end(),
                "priority": priority,
            })

    matches.sort(key=lambda item: (item["start"], item["priority"]))

    results = []
    occupied_positions = []

    for match in matches:
        overlaps = any(
            match["start"] < end and match["end"] > start
            for start, end in occupied_positions
        )

        if overlaps:
            continue

        results.append({
            "type": match["type"],
            "coordinates": match["coordinates"],
        })

        occupied_positions.append((match["start"], match["end"]))

    return results
