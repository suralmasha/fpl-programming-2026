"""
Что происходит при запуске pytest:
1. client.post(...) формирует POST-запрос. Аргумент json= превращает Python-словарь в JSON-тело запроса.
2. TestClient передает запрос приложению внутри процесса.
    FastAPI находит маршрут /tokenize, проверяет тело по схеме TextRequest и вызывает настоящий обработчик.
3. Обработчик приводит текст к нижнему регистру, разбивает его на слова и возвращает первые 2.
    Клиент получает ответ, а response.json() преобразует его JSON-тело обратно в Python-список.
4. Первый assert проверяет, что запрос завершился успешно. Второй проверяет что именно вернул эндпоинт.
    Если обработчик проигнорирует limit и вернет 3 слова, статус останется 200, но тест упадет на второй проверке.
"""

import pytest
from fastapi.testclient import TestClient

from .tokenize_task import app

client = TestClient(app)


def test_status():
    assert client.post('/tokenize', json={'text': 'Два слова', 'lowercase': True}).status_code == 200


@pytest.mark.parametrize('limit, expected', [(1, ['два']), (2, ['два', 'слова'])])
def test_tokens(limit, expected):
    response = client.post('/tokenize', json={'text': 'Два слова', 'lowercase': True, 'limit': limit})
    assert response.json() == expected


@pytest.mark.parametrize('body, field', [
    ({'text': 'Кот'}, 'lowercase'),
    ({'text': 'Кот', 'lowercase': True, 'limit': 0}, 'limit'),
    ({'text': 'Кот', 'lowercase': True, 'min_length': 0}, 'min_length')
])
def test_invalid_input(body, field):
    response = client.post('/tokenize', json=body)
    assert response.status_code == 422
    assert any(error['loc'] == ['body', field] for error in response.json()['detail'])


def test_filter_before_limit():
    response = client.post('/tokenize', json={'text': 'Я вижу ДОМ', 'lowercase': True, 'min_length': 3, 'limit': 1})
    assert response.json() == ['вижу']
