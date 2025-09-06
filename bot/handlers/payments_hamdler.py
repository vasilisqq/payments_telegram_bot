from aiogram import Router, F
from aiogram.types import PreCheckoutQuery, ContentType, Message


router = Router()

@router.pre_checkout_query()
async def pre_checkout_query(pre_checkout_q: PreCheckoutQuery) -> None:
    await pre_checkout_q.answer(ok=True)


@router.message(F.successful_payment)
async def successful_payment(message: Message) -> None:
    await message.answer("SUCCESSFUL PAYMENT")