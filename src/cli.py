
from pathlib import Path

from .extractor import extract_coordinates


def get_text_from_terminal():
    print("Введите текст с координатами.")
    print("Для завершения ввода нажмите Enter на пустой строке:")

    lines = []

    while True:
        line = input()

        if not line:
            break

        lines.append(line)

    return "\n".join(lines)


def get_text_from_file():
    file_path = input("Введите путь к текстовому файлу: ")

    path = Path(file_path)

    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Ошибка: файл не найден.")
    except OSError:
        print("Ошибка при чтении файла.")
    except UnicodeDecodeError:
        print("Ошибка: файл должен быть в кодировке UTF-8.")

    return None


def print_results(text):
    results = extract_coordinates(text)

    if not results:
        print("Координаты не найдены.")
        return

    print("\nНайденные координаты:")

    for number, result in enumerate(results, start=1):
        print(
            f"{number}. "
            f"{result['type']}: "
            f"{result['coordinates']}"
        )


def run_cli():
    while True:
        print("\n=== Coordinate Extractor ===")
        print("1. Ввести текст в терминале")
        print("2. Прочитать текст из файла")
        print("Для выхода введите exit")

        choice = input("Выберите способ ввода: ").strip()

        if choice.lower() == "exit":
            print("Завершение программы.")
            break

        if choice == "1":
            text = get_text_from_terminal()
        elif choice == "2":
            text = get_text_from_file()
        else:
            print("Некорректный выбор.")
            continue

        if text is None:
            continue

        print_results(text)
