class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)


if __name__ == "__main__":
    result = Number(2) + Number(3)
    print(result.value)    # 5