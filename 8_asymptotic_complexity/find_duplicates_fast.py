"""Задача: посчитать, сколько раз выполняется каждая операция и сколько она стоит."""

from collections.abc import Hashable

# from typing import TypeVar
# T = TypeVar("T", bound=Hashable)


def find_duplicates[T: Hashable](items: list[T]) -> list[T]:
    """
    Найти дубликаты в списке.

    :param items: Список хешируемых элементов.
    :return: Список найденных дубликатов.
    """
    seen = set()  # все встреченные элементы
    duplicates_seen = set()  # уже добавленные в результат дубликаты

    for item in items:
        if item in seen and item not in duplicates_seen:
            duplicates_seen.add(item)
        seen.add(item)

    return list(duplicates_seen)


if __name__ == "__main__":
    test_items = ["кот", "пёс", "кот", "дом", "пёс", "кот"]

    print(find_duplicates(test_items))  # ['кот', 'пёс']
