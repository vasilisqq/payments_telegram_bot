import asyncio
from bot.callbacks import main_callbacks_router
from bot.commands import main_commands_router
from bot.handlers import main_payments_router
from loader import bot, dp, cp


async def main() -> None:
    dp.include_routers(
        main_payments_router,
        main_commands_router,
        main_callbacks_router,
    )
    await dp.start_polling(bot)
    await cp.start_polling()


if __name__ == "__main__":
    asyncio.run(main())