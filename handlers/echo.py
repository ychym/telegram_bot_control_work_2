from aiogram import Router, F

from aiogram.types import Message

router_echo = Router()

@router_echo.message(F.text)
async def echo(message: Message):
       await message.answer(f'There is no command - {message.text}')
