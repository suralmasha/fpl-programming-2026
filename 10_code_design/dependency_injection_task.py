class FileStorage:
    def save(self, text: str) -> None:
        with open("result.txt", "w", encoding="utf-8") as file:
            file.write(text)


class TextAnalyzer:
    def __init__(self) -> None:
        self.storage = FileStorage()

    def analyze(self, text: str) -> int:
        word_count = len(text.split())
        self.storage.save(f"Количество слов: {word_count}")
        return word_count


if __name__ == "__main__":
    analyzer = TextAnalyzer()
    result = analyzer.analyze("кот спит на диване")

    print(result)  # 4