import os
from typing import Iterator


def average_generator(file_path: str) -> Iterator[float]:
    """
    Генератор для инкрементного вычисления среднего значения.
    Построчно считывает данные, обновляя общую сумму и счетчик.
    """
    total_sum: float = 0.0
    count: int = 0

    if not os.path.exists(file_path):
        print(f"Ошибка: Файл {file_path} не найден.")
        return

    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                total_sum += float(line)
                count += 1
                yield total_sum / count
            except ValueError:
                continue


def main() -> None:
    """Демонстрация работы инкрементного вычисления на числовых данных"""
    data_file: str = "performance_stats.txt"

    test_data: list[str] = ["10.5\n", "20.0\n", "34.5\n", "40.0\n", "55.0\n"]
    with open(data_file, 'w', encoding='utf-8') as f:
        f.writelines(test_data)

    print(f"{'Шаг':<5} | {'Текущее среднее':<15}")
    print("-" * 25)

    try:
        step: int = 1
        for current_avg in average_generator(data_file):
            print(f"{step:<5} | {current_avg:<15.2f}")
            step += 1
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")


if __name__ == "__main__":
    main()
