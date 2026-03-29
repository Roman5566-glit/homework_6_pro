from typing import Generator


def even_numbers(max_value: int) -> Generator[int, None, None]:
    """Генератор чётных чисел до max_value включительно"""
    n = 0
    while n <= max_value:
        yield n
        n += 2


if __name__ == "__main__":
    output_file = "even_numbers.txt"

    with open(output_file, "w", encoding="utf-8") as f:
        for number in even_numbers(100):
            f.write(f"{number}\n")
