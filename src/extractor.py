
import re

from patterns import GPS_PATTERN


def extract_coordinates(text):
    results = []

    for match in re.finditer(GPS_PATTERN, text):
        results.append({
            "type": "GPS",
            "coordinates": match.group()
        })

    return results
