from pathlib import Path
from typing import Iterator, Tuple


class DirectoryFileIterator:
    """
    Итератор для перебора файлов в указанном каталоге.
    Возвращает кортеж с именем файла и его размером в байтах.
    """

    def __init__(self, directory_path: str):
        """Инициализирует путь к каталогу и создает генератор файлов"""
        self.path = Path(directory_path)
        if not self.path.is_dir():
            raise ValueError(f"Путь {directory_path} не является директорией")

        self._file_generator = (f for f in self.path.iterdir() if f.is_file())

    def __iter__(self) -> Iterator[Tuple[str, int]]:
        """Возвращает объект итератора"""
        return self

    def __next__(self) -> Tuple[str, int]:
        """Возвращает следующий файл или вызывает StopIteration"""
        file = next(self._file_generator)
        return file.name, file.stat().st_size


def main():
    """Пример использования итератора"""

    target_dir = "."

    print(f"{'Название файла':<40} | {'Размер (байт)':<15}")
    print("-" * 60)

    try:
        file_iterator = DirectoryFileIterator(target_dir)
        for name, size in file_iterator:
            print(f"{name:<40} | {size:<15}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
