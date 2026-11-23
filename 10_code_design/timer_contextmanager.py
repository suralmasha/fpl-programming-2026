from contextlib import contextmanager
from time import perf_counter, sleep


@contextmanager
def timer(name: str):
    print(f"Начало: {name}")
    start = perf_counter()

    try:
        yield  # Здесь выполняется код внутри with
    finally:
        elapsed = perf_counter() - start
        print(f"Завершение: {name}. Время: {elapsed:.2f} сек.")


def analyze_text(text):
    return text.split()


if __name__ == "__main__":
    with timer("Обработка данных"):
        print("Обрабатываем данные...")
        sleep(1)
        # raise ValueError("Ошибка обработки")

    print("Программа продолжает работу")

    # Что происходит:
    # 1. При входе в `with` выполняется код до `yield`: сообщение и запуск таймера
    # 2. На `yield` выполнение контекстного менеджера приостанавливается и запускается код внутри `with`
    # 3. При выходе из блока выполняется код после `yield`, в том числе `finally`
    # 4. `finally` выполняется, но сам контекстный менеджер не обрабатывает и не подавляет ошибку

    with timer("Обработка текстов"):
        first = analyze_text("Первый текст")
        second = analyze_text("Второй текст")

        # Здесь измеряется весь блок целиком, даже если в нем несколько вызовов и других операций
        # Контекстный менеджер подходит, когда нужно обозначить границы работы с ресурсом или временного состояния

