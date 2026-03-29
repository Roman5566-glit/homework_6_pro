from typing import Iterator


class ReverseFileReader:
    """Итератор для чтения файла с конца построчно"""

    def __init__(self, file_path: str) -> None:
        """Сохраняет путь к файлу"""
        self.file_path: str = file_path
        self._lines: list[str] = []
        self._index: int = -1

    def __iter__(self) -> Iterator[str]:
        """Читает файл и готовит обход с конца"""
        with open(self.file_path, "r", encoding="utf-8") as file:
            self._lines = file.readlines()

        self._index = len(self._lines) - 1
        return self

    def __next__(self) -> str:
        """Возвращает следующую строку с конца"""
        if self._index < 0:
            raise StopIteration

        line = self._lines[self._index].rstrip("\n")
        self._index -= 1
        return line


if __name__ == "__main__":
    reader = ReverseFileReader("myfile.txt")

    for line in reader:
        print(line)
