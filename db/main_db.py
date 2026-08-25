import aiosqlite
from db import queries

path_db = 'db/bot.db'


async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.create_table_books)
        await conn.execute(queries.create_table_book_details)
        await conn.commit()
    print('DB enabled!')


async def add_book_db(book_id, name, author):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_book, (book_id, name, author))
        await conn.commit()


async def add_book_details_db(book_id, genre):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_book_details, (book_id, genre))
        await conn.commit()


async def get_book_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.select_book)
        products = await cursor.fetchall()
    return products
