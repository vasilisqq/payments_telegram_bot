from aiogram import Router
from .payments_hamdler import router as payment_router

main_payments_router = Router()
main_payments_router.include_routers(
    payment_router
)