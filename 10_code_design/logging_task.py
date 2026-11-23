"""
Доработайте функцию analyze_file:
1. Обработайте ситуацию, когда файла не существует.
2. Запишите сообщение об ошибке в лог, указав путь к файлу.
3. Решите, что функция должна вернуть, если файл не удалось прочитать.
4. Проверьте программу с существующим и несуществующим файлом.
"""

import logging
from pathlib import Path


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def analyze_file(path: Path) -> int | None:
    logger.info("Начало анализа файла: %s", path)

    # TODO: обработать отсутствие файла
    text = path.read_text(encoding="utf-8")
    word_count = len(text.split())

    logger.info("Анализ завершён. Количество слов: %s", word_count)
    return word_count


if __name__ == "__main__":
    file_path = Path("text.txt")
    result = analyze_file(file_path)

    print("Результат:", result)
