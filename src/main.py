
from extractor import extract_coordinates


def main():
    text = """
    Coordinates:
    59.93428, 30.33510
    -33.8688, 151.2093
    Invalid: 95.123, 200.456
    """

    results = extract_coordinates(text)

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
