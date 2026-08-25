from aiogram import Router, F

from aiogram.filters import Command
from aiogram.types import Message

from config import bot 

from db import main_db

router_commands = Router()

@router_commands.message(Command('start'))
async def start_command(message: Message, bot):
       await message.answer('Hi!')

@router_commands.message(Command('books'))
async def get_books(message: Message):
    books = await main_db.get_book_db()

    if not books:
        await message.answer('No data!')
        return
    else:
        for book_id, name, author, genre in books:
            await message.answer(f'ID - {book_id}\nName - {name}\nAuthor - {author}\nGenre - {genre}\n')
