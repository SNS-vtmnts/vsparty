from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# # Функция инициализации базы (вызывается при старте)
# def init_db():
#     connection = sqlite3.connect('base.db')
#     cursor = connection.cursor()
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS asorti 
#         (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price INTEGER)
#     ''')
#     connection.commit()
#     connection.close()
#     print("--- БАЗА ДАННЫХ ИНИЦИАЛИЗИРОВАНА ---")

# # Запускаем создание базы сразу
# init_db()

def clear():# база жданных очистка
    conn = sqlite3.connect('base.db')
    conn.execute('DELETE FROM asorti')
    conn.commit()
    conn.close()
    print("БАЗА ОЧИЩЕНА")



# Схемы данных
class OrderData(BaseModel):
    item_name: str
    price: int
class DiscountRequest(BaseModel): # Исправили опечатку
    item_name: str
    info: str


# Функция сохранения (универсальная)
def save_to_db(name: str, price: int):
    connection = sqlite3.connect('base.db')
    cursor = connection.cursor()
    # Создаем таблицу, если её вдруг нет (чтобы не упало)
    cursor.execute('CREATE TABLE IF NOT EXISTS asorti (name TEXT, price INTEGER)')
    cursor.execute('INSERT INTO asorti (name, price) VALUES (?, ?)', (name, price))
    connection.commit()
    connection.close()

@app.post("/order")
async def create_order(order: OrderData):
    save_to_db(order.item_name, order.price)
    return {"status": "success"}

@app.post("/discount")
async def get_discount(data: DiscountRequest):
    # Логика: записываем скидочный запрос с ценой 0
    save_to_db(f"СКИДКА: {data.item_name}", 0)
    # Возвращаем JSON, а не просто текст!
    return {"status": "success", "detail": "Скидка запрошена"}


# Если хочешь очистить базу — создай отдельный эндпоинт или запусти скрипт отдельно





clear()  # Чистка всех данных в базе данных
# init_db()
