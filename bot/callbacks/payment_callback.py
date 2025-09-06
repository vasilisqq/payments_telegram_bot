from aiogram import Router, F
from aiogram.types import CallbackQuery
from loader import cp
from payments import create_ton_payment, create_sbp_payment, create_stars_invoice

router = Router()
@router.callback_query(F.data == "pay_sbp")
async def process_sbp_payment(callback: CallbackQuery) -> None:
    await create_sbp_payment(callback.bot, callback.message.chat.id)


@router.callback_query(F.data == "pay_ton")
async def process_ton_payment(callback: CallbackQuery) -> None:
    invoice = await create_ton_payment(callback.message)
    await callback.message.answer(
        invoice.bot_invoice_url
    )


@router.callback_query(F.data == "pay_stars")
async def process_stars_payment(callback: CallbackQuery) -> None:
    await create_stars_invoice(callback.bot, callback.message.chat.id)

