from aiogram import Router
from .payment_callback import router as payment_router

main_callbacks_router = Router()
main_callbacks_router.include_routers(
    payment_router
)