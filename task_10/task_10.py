import zipfile
import os
from typing import Optional, Type, List


class ZipArchiver:
    """
    Контекстный менеджер для работы с ZIP-архивами.
    Автоматически создает архив и закрывает его после выхода из контекста.
    """

    def __init__(self, archive_path: str):
        """Инициализация пути к архиву"""
        self.archive_path = archive_path
        self.zip_file: Optional[zipfile.ZipFile] = None

    def __enter__(self) -> 'ZipArchiver':
        """Открывает архив для записи при входе в блок with"""
        self.zip_file = zipfile.ZipFile(self.archive_path, 'w')
        return self

    def add(self, file_to_add: str) -> None:
        """Добавляет указанный файл в открытый архив"""
        if self.zip_file and os.path.exists(file_to_add):
            self.zip_file.write(file_to_add)
        else:
            raise FileNotFoundError(f"Файл {file_to_add} не найден.")

    def __exit__(
            self,
            exc_type: Optional[Type[BaseException]],
            exc_val: Optional[BaseException],
            exc_tb: Optional[any]
    ) -> bool:
        """Закрывает архив, сохраняя данные, даже если возникла ошибка"""
        if self.zip_file:
            self.zip_file.close()

        if exc_type:
            print(f"Произошла ошибка во время архивации: {exc_val}")

        return False


def main():
    """Пример использования согласно материалам занятия"""
    files = ["test_1.txt", "test_2.txt"]

    for name in files:
        with open(name, "w", encoding="utf-8") as f:
            f.write(f"Содержимое файла {name}")

    archive_name = "backup.zip"

    print(f"Начинаем процесс архивации в {archive_name}...")

    try:
        with ZipArchiver(archive_name) as archiver:
            for file_path in files:
                archiver.add(file_path)
                print(f"Добавлен: {file_path}")

        print("Архивация завершена успешно.")
    except Exception as e:
        print(f"Критическая ошибка: {e}")


if __name__ == "__main__":
    main()
