from typing import Generator


def filter_lines(file_path: str, keyword: str) -> Generator[str, None, None]:
    """Генератор строк с ключевым словом"""
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if keyword in line:
                yield line


if __name__ == "__main__":
    input_file = "input.txt"
    output_file = "output.txt"
    keyword = "ERROR"

    with open(output_file, "w", encoding="utf-8") as out_file:
        for line in filter_lines(input_file, keyword):
            out_file.write(line)
