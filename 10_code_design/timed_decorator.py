from functools import wraps
from time import perf_counter


def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()

        try:
            return func(*args, **kwargs)
        finally:  # выполняет завершающее действие, но сам по себе не перехватывает исключение
            elapsed = perf_counter() - start
            print(f"{func.__name__}: {elapsed:.4f} сек.")

    return wrapper


@timed
def analyze_text(text):
    # raise ValueError("Ошибка анализа")
    return text.split()


if __name__ == "__main__":
    analyze_text("Привет, мир!")  # analyze_text: 0.0000 сек.
