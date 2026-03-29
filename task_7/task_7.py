import os
from typing import Iterator


def error_log_generator(file_path: str) -> Iterator[str]:
    """Генератор, который читает файл построчно и возвращает строки с кодами ответов 4XX или 5XX"""
    if not os.path.exists(file_path):
        print(f"Ошибка: Файл {file_path} не найден.")
        return

    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.split()

            for part in parts:
                if part.isdigit() and len(part) == 3 and part[0] in ('4', '5'):
                    yield line
                    break


def process_logs(input_file: str, output_file: str) -> None:
    """Использует генератор для фильтрации логов и записывает ошибки в новый файл"""
    error_count = 0

    with open(output_file, 'w', encoding='utf-8') as out_f:
        for error_line in error_log_generator(input_file):
            out_f.write(error_line)
            error_count += 1

    print(f"Обработка завершена. Найдено и сохранено ошибок: {error_count}")
    print(f"Результаты записаны в: {output_file}")


def create_sample_log(file_path: str) -> None:
    """Создает демонстрационный лог-файл"""
    sample_data = [
        '127.0.0.1 - - "GET /index.html" 200 1024\n',
        '192.168.1.1 - - "POST /login" 401 512\n',
        '127.0.0.1 - - "GET /admin" 403 256\n',
        '10.0.0.5 - - "GET /api/data" 200 2048\n',
        '192.168.1.50 - - "GET /config" 500 128\n',
        '127.0.0.1 - - "GET /home" 200 3042\n',
        '8.8.8.8 - - "GET /not-found" 404 64\n'
    ]
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(sample_data)


def main():
    """Основная точка входа в программу"""
    log_file = "web_server_access.log"
    output_file = "analytics_errors.log"

    create_sample_log(log_file)

    process_logs(log_file, output_file)


if __name__ == "__main__":
    main()
