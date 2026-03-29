import os
from typing import Iterator


def binary_block_reader(file_path: str, block_size: int = 1024) -> Iterator[bytes]:
    """
    Генератор для чтения бинарных файлов блоками заданного размера.
    Позволяет обрабатывать огромные файлы, не загружая их целиком в RAM.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл {file_path} не найден.")

    with open(file_path, 'rb') as file:
        while True:
            block = file.read(block_size)
            if not block:
                break
            yield block


def main() -> None:
    """Демонстрация работы с бинарным файлом и подсчет прочитанных байт"""
    source_file: str = "large_data.bin"
    chunk_size: int = 1024
    total_bytes_read: int = 0

    with open(source_file, 'wb') as f:
        f.write(os.urandom(5120))

    print(f"--- Начало чтения файла: {source_file} ---")
    print(f"{'Блок':<10} | {'Размер блока (байт)':<20}")
    print("-" * 35)

    try:
        block_count: int = 1
        for data_block in binary_block_reader(source_file, chunk_size):
            current_block_size: int = len(data_block)
            total_bytes_read += current_block_size

            print(f"{block_count:<10} | {current_block_size:<20}")
            block_count += 1

        print("-" * 35)
        print(f"Итого прочитано байт: {total_bytes_read}")

    except Exception as e:
        print(f"Произошла ошибка при чтении: {e}")


if __name__ == "__main__":
    main()
