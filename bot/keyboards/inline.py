from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def payment_methods_keyboard() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="СБП", callback_data="pay_sbp")],
        [InlineKeyboardButton(text="TON (криптовалюта)", callback_data="pay_ton")],
        [InlineKeyboardButton(text="Telegram Stars", callback_data="pay_stars")]
    ])
    return keyboard