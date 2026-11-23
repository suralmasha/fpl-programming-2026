"""Задача: посчитать, сколько раз выполняется каждая операция и сколько она стоит."""

from typing import Any


def find_duplicates(items: list[Any]) -> list[Any]:
    """
    Найти дубликаты в списке.

    :param items: Исходный список.
    :return: Список найденных дубликатов.
    """
    duplicates = []

    for item in items:
        if items.count(item) > 1 and item not in duplicates:
            duplicates.append(item)

    return duplicates


if __name__ == "__main__":
    test_items = ["кот", "пёс", "кот", "дом", "пёс", "кот"]

    print(find_duplicates(test_items))  # ['кот', 'пёс']
