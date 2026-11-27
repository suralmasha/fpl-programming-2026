from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class TextRequest(BaseModel):
    text: str = Field(min_length=1)
    lowercase: bool
    limit: int = Field(default=10, ge=1, le=100)
    tags: list[str] = Field(default_factory=list)


@app.post('/tokenize')
def tokenize(body: TextRequest):
    text = body.text.lower() if body.lowercase else body.text
    return text.split()[:body.limit]


"""
Задание 1. Соберите запрос curl к POST /tokenize для текста «Я вижу ДОМ».
Включите lowercase и установите limit=2. Предскажите статус и ответ.
Затем удалите обязательное поле lowercase и объясните ответ сервера.

Задание 2. Добавьте в TextRequest поле min_length: целое число не меньше 1,
по умолчанию 1. Это минимальная длина слова, а не длина входного текста.
Отфильтруйте слова до применения limit.
Для «Я вижу ДОМ», lowercase=true, min_length=3, limit=1 ожидается ["вижу"].
Проверьте, что min_length=0 вызывает ошибку 422.
"""
