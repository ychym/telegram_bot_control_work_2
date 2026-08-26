from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from db import main_db

router_fsm = Router()

class AddBook(StatesGroup):
    book_id = State()
    name = State()
    author = State()
    genre = State()
    
@router_fsm.message(Command('cancel'))
async def cancel_state(message: Message, state: FSMContext):
    await message.answer('State stopped')
    await state.clear()

@router_fsm.message(Command('add_book'))
async def add_start_fsm(message: Message, state: FSMContext):
    await message.answer('Book book id?')
    await state.set_state(AddBook.book_id)

@router_fsm.message(AddBook.book_id)
async def add_book_id(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer('Enter number!')
    else:
        await state.update_data(book_id = message.text)
        await message.answer('Book name?')
        await state.set_state(AddBook.name)

@router_fsm.message(AddBook.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name = message.text)
    await message.answer("Who's the author of the movie?")
    await state.set_state(AddBook.author)

@router_fsm.message(AddBook.author)
async def add_author(message: Message, state: FSMContext):
    await state.update_data(author = message.text)
    await message.answer("What's the genre of the book?")
    await state.set_state(AddBook.genre)

@router_fsm.message(AddBook.genre)
async def add_genre(message: Message, state: FSMContext):
    data = await state.update_data(genre = message.text)

    await main_db.add_book_db(book_id=data['book_id'], name=data['name'], author=data['author'])
    await main_db.add_books_detail_db(book_id=data['book_id'], genre=data['genre'])

    await state.clear()