"""
Задача - реализовать два магических метода:
    __len__ - возвращает количество сохраненных результатов.
    __add__ - объединяет результаты двух коллекций и возвращает новую коллекцию, не изменяя исходные.
"""

class AnalysisResults:
    """Коллекция числовых результатов анализа."""

    def __init__(self, results: list[int]) -> None:
        self.results = results

    # TODO: реализуйте __len__

    # TODO: реализуйте __add__


if __name__ == "__main__":
    first = AnalysisResults([120, 85, 100])
    second = AnalysisResults([75, 90])

    print(len(first))       # 3
    print(len(second))      # 2

    combined = first + second

    print(combined.results)  # [120, 85, 100, 75, 90]
    print(first.results)     # [120, 85, 100]
    print(second.results)    # [75, 90]

    # combined_int = first + 5
    # print(combined.results)

