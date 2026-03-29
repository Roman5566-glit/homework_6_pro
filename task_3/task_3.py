import os
import csv
from typing import Iterator, Dict
from PIL import Image


class ImageMetadataIterator:
    """Итератор по изображениям с извлечением метаданных"""

    def __init__(self, folder_path: str) -> None:
        """Сохраняет путь к папке"""
        self.folder_path: str = folder_path
        self._files: list[str] = []
        self._index: int = 0

    def __iter__(self) -> Iterator[Dict[str, str]]:
        """Собирает список изображений"""
        self._files = [
            f for f in os.listdir(self.folder_path)
            if f.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif"))
        ]
        self._index = 0
        return self

    def __next__(self) -> Dict[str, str]:
        """Возвращает метаданные следующего изображения"""
        if self._index >= len(self._files):
            raise StopIteration

        file_name = self._files[self._index]
        self._index += 1

        file_path = os.path.join(self.folder_path, file_name)

        with Image.open(file_path) as img:
            width, height = img.size
            format_ = img.format

        return {
            "filename": file_name,
            "width": str(width),
            "height": str(height),
            "format": format_,
        }


if __name__ == "__main__":
    folder = "images"
    output_file = "images/images_info.csv"

    iterator = ImageMetadataIterator(folder)

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["filename", "width", "height", "format"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()

        for data in iterator:
            writer.writerow(data)
