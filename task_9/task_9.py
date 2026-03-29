import os
from typing import Optional, Type, Any


class SimpleFileBackup:
    """Контекстный менеджер для отката изменений"""

    def __init__(self, file_path: str):
        """Инициализирует пути"""
        self.file_path = file_path
        self.backup_path = file_path + ".tmp_bak"
        self._content_before: Optional[str] = None

    def __enter__(self) -> str:
        """При входе создаем копию данных вручную через чтение/запись"""
        if os.path.exists(self.file_path):
            with open(self.file_path, 'r', encoding='utf-8') as original:
                self._content_before = original.read()

            with open(self.backup_path, 'w', encoding='utf-8') as backup:
                backup.write(self._content_before)

            print(f"--- Создан временный бэкап: {self.backup_path}")

        return self.file_path

    def __exit__(
            self,
            exc_type: Optional[Type[BaseException]],
            exc_val: Optional[BaseException],
            exc_tb: Optional[Any]
    ) -> bool:
        """Если была ошибка - восстанавливаем из строки или файла"""
        if exc_type is not None:
            print(f"--- Ошибка в коде: {exc_val}. Откатываем изменения...")

            if self._content_before is not None:
                with open(self.file_path, 'w', encoding='utf-8') as f:
                    f.write(self._content_before)

            print("--- Файл восстановлен в исходное состояние.")
        else:
            print("--- Ошибок нет. Изменения подтверждены.")

        if os.path.exists(self.backup_path):
            os.remove(self.backup_path)

        return False


def main():
    """Пример работы как на занятии"""
    filename = "important.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("Важный текст (версия 1)")

    print("\n[Проверка отката]")
    try:
        with SimpleFileBackup(filename) as path:
            with open(path, "w", encoding="utf-8") as f:
                f.write("Этот текст сотрется при ошибке")
                print("Записали новый текст...")

            raise ValueError("Что-то сломалось!")
    except ValueError as e:
        print(f"Поймали ошибку: {e}")

    with open(filename, "r", encoding="utf-8") as f:
        print(f"Содержимое файла после всего: {f.read()}")


if __name__ == "__main__":
    main()
