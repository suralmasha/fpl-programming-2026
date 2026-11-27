import sqlite3
from contextlib import closing

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

app = FastAPI()
DATABASE = 'texts.db'


class Text(BaseModel):
    text: str


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.execute('CREATE TABLE IF NOT EXISTS texts (id INTEGER PRIMARY KEY, text TEXT NOT NULL)')
    return connection


@app.post('/texts', status_code=201)
def create_text(body: Text):
    with closing(connect()) as connection, connection:
        cursor = connection.execute('INSERT INTO texts (text) VALUES (?)', (body.text,))
        return {'id': cursor.lastrowid, 'text': body.text}


@app.get('/texts/{text_id}')
def get_text(text_id: int):
    with closing(connect()) as connection:
        row = connection.execute('SELECT id, text FROM texts WHERE id = ?', (text_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail='Текст не найден')
    return {'id': row[0], 'text': row[1]}


@app.patch('/texts/{text_id}')
def update_text(text_id: int, body: Text):
    with closing(connect()) as connection, connection:
        cursor = connection.execute('UPDATE texts SET text = ? WHERE id = ?', (body.text, text_id))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail='Текст не найден')
    return {'id': text_id, 'text': body.text}


@app.delete('/texts/{text_id}', status_code=204)
def delete_text(text_id: int):
    with closing(connect()) as connection, connection:
        cursor = connection.execute('DELETE FROM texts WHERE id = ?', (text_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail='Текст не найден')
    return Response(status_code=204)
