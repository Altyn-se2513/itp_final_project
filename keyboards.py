from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎮 Новая игра")],
            [KeyboardButton(text="📊 Мой счёт")]
        ],
        resize_keyboard=True
    )