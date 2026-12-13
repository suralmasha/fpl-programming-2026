# ruff: noqa: INP001
import logging
from statistics import median, quantiles
from time import perf_counter

from txt_analyzer import Params, Response, analyze_text

REPEATS = 100
logger = logging.getLogger(__name__)


def run_batch(inputs: list[Params]) -> list[Response]:
    """
    Анализирует пакет текстов.

    :param inputs: Запросы на анализ.
    :return: Результаты в порядке запросов.
    """
    return [analyze_text(params) for params in inputs]


def main() -> None:
    """Измеряет время анализа пакетов разного размера."""
    for size in (10, 100, 1000):
        inputs = [Params(text=f'Это тестовый текст текст номер {i}. ' * 8, top_n=2) for i in range(size)]
        run_batch(inputs)  # Прогрев вне замера

        samples_ms = []
        for _ in range(REPEATS):
            start = perf_counter()
            result = run_batch(inputs)
            elapsed_ms = (perf_counter() - start) * 1000
            samples_ms.append(elapsed_ms)

            # Проверка нужна только для самоконтроля бенчмарка, ее можно отключить при запуске с -O.
            assert len(result) == len(inputs)  # noqa: S101
            del result  # Освобождаем результат вне замера

        p50 = median(samples_ms)
        p95 = quantiles(samples_ms, n=100, method='inclusive')[94]
        logger.info(
            'Completed batch benchmark',
            extra={
                'params': {
                    'batch_size': size,
                    'p50_ms': round(p50, 3),
                    'p95_ms': round(p95, 3),
                    'min_ms': round(min(samples_ms), 3),
                    'max_ms': round(max(samples_ms), 3),
                },
            },
        )


if __name__ == '__main__':
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter('%(message)s | %(params)s'))
    logger.addHandler(handler)
    logger.propagate = False
    main()
