from aiogram.types import LabeledPrice, Message
from config import settings
from aiogram import Bot
from loader import cp
from aiosend.types import Invoice


async def create_sbp_payment(bot:Bot, chat_id:int) -> None:
    PRICE = LabeledPrice(label="Подписка на 1 месяц", amount=500*100)  # в копейках (руб)
    await bot.send_invoice(chat_id=chat_id,
                           title="Подписка на бота",
                           description="Активация подписки на бота на 1 месяц",
                           payload="test-invoice-payload",
                           provider_token=settings.PAYMENT_TOKEN,
                           currency="rub",
                           prices=[PRICE],
                           )


async def create_ton_payment(message: Message) -> Invoice:
    invoice = await cp.create_invoice(
        2, "TON"
    )
    invoice.poll(
        message=message
    )
    return invoice


async def create_stars_invoice(bot: Bot, chat_id: int) -> None:
    PRICE = LabeledPrice(label="Подписка на 1 месяц", amount=1)
    await bot.send_invoice(
        chat_id=chat_id,
        title="Подписка на бота",
        description="Активация подписки на бота на 1 месяц",
        payload="test-invoice-payload",
        provider_token="", # Здесь должен быть токен провайдера платежей, если используется (вроде как пустая строка и есть оплата звездами)
        currency="XTR", # Валюта для Telegram Stars
        prices=[PRICE]
    )