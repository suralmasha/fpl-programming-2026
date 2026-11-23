class Word:
    def __init__(self, text: str) -> None:
        self.text = text

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Word):
            return NotImplemented
        return self.text == other.text


if __name__ == "__main__":
    print(Word("кот") == Word("кот"))  # True

    a = Word("кот")
    b = Word("кот")
    c = a

    print(a == b)  # True: тексты совпадают, это определяет __eq__
    print(a is b)  # False: это два разных объекта

    print(a is c)  # True: a и c ссылаются на один объект
    print(a is not b)  # True: a и b ссылаются на разные объекты