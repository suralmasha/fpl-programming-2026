"""
Smoke-тест - короткая проверка, что приложение запускается и его основные функции работают.

Требуют запущенного сервиса на http://localhost:8000 (например, `make up` или `make api`).
Если сервис не запущен, тесты этого файла пропускаются автоматически.

Допустим, все Python-тесты зеленые, а в Dockerfile указали неверный путь к приложению или опубликовали другой порт.
TestClient такого сбоя не увидит.
"""
import os

import pytest
import requests

base_url = 'http://localhost:8000'  # предполагаем, что сервис в контейнере запущен на 8000 порту


def _service_is_up() -> bool:
    """
    Проверка доступности сервиса.

    :return: True, если сервис отвечает на GET /ping
    """
    try:
        response = requests.get(f'{base_url}/ping')
    except requests.ConnectionError:
        return False
    return response.status_code == 200


pytestmark = pytest.mark.skipif(
    not _service_is_up(),
    reason=f'сервис не запущен на {base_url} - запустите его (make up или make api) и повторите запуск',
)


def test_ping():
    url = f'{base_url}/ping'  # http://localhost:8000/ping
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()

    assert data['message'] == 'pong'


def test_api_in_docker():
    url = f'{base_url}/analyze'
    payload = {'text': 'hello world hello', 'top_n': 2}
    response = requests.post(url, json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data['words'] == 3
    assert ['hello', 2] in data['top_words']


def test_analyze_empty_text():
    url = f'{base_url}/analyze'
    payload = {'text': '', 'top_n': 3}
    response = requests.post(url, json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data['words'] == 0
    assert data['top_words'] == []
