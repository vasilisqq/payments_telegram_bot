from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message
from bot.keyboards.inline import payment_methods_keyboard


router = Router()

@router.message(Command("start"))
async def start_bot(message: Message) -> None:
    await message.answer("bot started")


@router.message(Command("buy"))
async def cmd_buy(message: Message) -> None:
    await message.answer("Выберите сервис для оплаты:",
                         reply_markup=payment_methods_keyboard())