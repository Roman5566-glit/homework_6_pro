import json
import os
from typing import Dict, Any, Optional, Type


class ConfigManager:
    """Контекстный менеджер для работы с JSON-конфигурациями. Автоматически загружает данные при входе и сохраняет при выходе"""

    def __init__(self, file_path: str):
        """Инициализирует менеджер путем к файлу"""
        self.file_path = file_path
        self.config: Dict[str, Any] = {}

    def __enter__(self) -> Dict[str, Any]:
        """Загружает конфигурацию из файла или создает пустой словарь"""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Предупреждение: Не удалось прочитать файл ({e}). Используем пустой конфиг.")
                self.config = {}
        else:
            self.config = {}

        return self.config

    def __exit__(
            self,
            exc_type: Optional[Type[BaseException]],
            exc_val: Optional[BaseException],
            exc_tb: Optional[Any]
    ) -> None:
        """Сохраняет текущее состояние конфигурации обратно в файл"""
        if exc_type is None:
            try:
                with open(self.file_path, 'w', encoding='utf-8') as f:
                    json.dump(self.config, f, indent=4, ensure_ascii=False)
                print(f"Изменения успешно сохранены в '{self.file_path}'.")
            except IOError as e:
                print(f"Ошибка при записи конфигурации: {e}")
        else:
            print(f"В процессе работы возникла ошибка ({exc_val}). Изменения не сохранены.")


def main():
    """Демонстрация работы контекстного менеджера"""
    config_file = "app_settings.json"

    print("--- Первый запуск ---")
    with ConfigManager(config_file) as cfg:
        cfg['app_name'] = "Arkonix System"
        cfg['version'] = "1.0.2"
        cfg['debug'] = True
        print(f"Настройки установлены: {cfg}")

    print("\n--- Второй запуск (обновление) ---")
    with ConfigManager(config_file) as cfg:
        print(f"Загружено из файла: {cfg}")
        cfg['version'] = "1.1.0"
        cfg['last_update'] = "2026-03-29"

    print("\n--- Третий запуск (симуляция ошибки) ---")
    try:
        with ConfigManager(config_file) as cfg:
            cfg['broken_key'] = "This should not be saved"
            raise RuntimeError("Критический сбой в логике приложения!")
    except RuntimeError as e:
        print(f"Поймано ожидаемое исключение: {e}")


if __name__ == "__main__":
    main()
