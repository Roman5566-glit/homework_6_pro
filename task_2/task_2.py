import uuid
from typing import Iterator


class UniqueIDGenerator:
    """Итератор, который генерирует уникальные ID"""

    def __init__(self) -> None:
        """Инициализация генератора"""
        self._generated: set[str] = set()

    def __iter__(self) -> Iterator[str]:
        """Возвращает сам итератор"""
        return self

    def __next__(self) -> str:
        """Генерирует следующий уникальный ID"""
        while True:
            new_id = str(uuid.uuid4())

            if new_id not in self._generated:
                self._generated.add(new_id)
                return new_id


if __name__ == "__main__":
    generator = UniqueIDGenerator()

    for _ in range(5):
        print(next(generator))
