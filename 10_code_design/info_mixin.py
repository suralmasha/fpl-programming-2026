class InfoMixin:
    def show_info(self) -> None:
        print(f"Тип: {type(self).__name__}")
        print(f"Данные: {self.__dict__}")


class TextAnalyzer(InfoMixin):
    def __init__(self, language: str) -> None:
        self.language = language


class TextRepository(InfoMixin):
    def __init__(self, path: str) -> None:
        self.path = path


# InfoMixin добавляет дополнительное поведение: вывод информации
# При этом TextAnalyzer и TextRepository могут выполнять свои основные, разные задачи


if __name__ == '__main__':
    analyzer = TextAnalyzer("ru")
    repository = TextRepository("texts.txt")

    analyzer.show_info()
    # Тип: TextAnalyzer
    # Данные: {'language': 'ru'}

    repository.show_info()
    # Тип: TextRepository
    # Данные: {'path': 'texts.txt'}
