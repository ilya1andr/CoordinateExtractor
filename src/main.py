
from .extractor import extract_coordinates


def main():
    text = """
    Координаты GPS:
    59.93428, 30.33510
    -33.8688, 151.2093

    Координаты СК-42:
    X: 6182129.2 Y: 7413520.8
    X=6182129.2, Y=7413520.8

    GPS в формате градусов, минут и секунд:
    55°45'14.5"N 37°37'21.0"E
    48°51'24.0"N 2°21'08.0"E

    Координаты ГСК-2011:
    55°45'14.5" с.ш. 37°37'21.0" в.д. 25.7 м

    Координаты ГСК-2011 XYZ:
    X: 6182129.2 Y: 7413520.8 Z: 25.7

    Координаты MGRS:
    37U CQ 12345 67890
    38T KM 1234 5678
    """

    results = extract_coordinates(text)

    if not results:
        print("Координаты не найдены.")
        return

    print("Найденные координаты:")

    for number, result in enumerate(results, start=1):
        print(
            f"{number}. "
            f"{result['type']}: "
            f"{result['coordinates']}"
        )


if __name__ == "__main__":
    main()
