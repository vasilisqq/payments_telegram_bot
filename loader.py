from aiogram import Bot, Dispatcher
from config import settings
from aiosend import CryptoPay, TESTNET


bot = Bot(settings.BOT_TOKEN)
cp = CryptoPay(settings.CRYPTO_TOKEN, TESTNET)
dp = Dispatcher()


@cp.invoice_polling()
async def check_paymnet(invoice, message):
    await message.answer("SUCCESSFUL PAYMENT")