class Dictionary:
    def __init__(self, words: list[str]) -> None:
        self.words = words

    def __contains__(self, word: str) -> bool:
        return word in self.words


dictionary = Dictionary(["кот", "собака"])

print("кот" in dictionary)      # True
print("птица" not in dictionary)    # True