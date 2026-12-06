
from extractor import extract_coordinates


def main():
    text = """
    GPS: 59.93428, 30.33510
    GPS: -33.8688, 151.2093

    SK-42: X: 6182129.2 Y: 7413520.8
    SK-42: X=6182129.2, Y=7413520.8

    GPS DMS: 55°45'14.5"N 37°37'21.0"E
    GPS DMS: 48°51'24.0"N 2°21'08.0"E
    """

    results = extract_coordinates(text)

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
