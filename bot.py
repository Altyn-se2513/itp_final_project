import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

from config import TOKEN
from game import HangmanGame
from storage import Storage
from keyboards import main_keyboard

bot = Bot(token=TOKEN)
dp = Dispatcher()

storage = Storage("data/scores.json")
games = {}


@dp.message(F.text == "/start")
async def start(message: Message):
    await message.answer(
        "Привет! Это игра 'Угадай слово'. Нажми 🎮 Новая игра",
        reply_markup=main_keyboard()
    )


@dp.message(F.text == "🎮 Новая игра")
async def new_game(message: Message):
    game = HangmanGame.new_game()
    games[message.from_user.id] = game

    await message.answer(
        f"Слово: {game.masked_word()}\n"
        f"Попытки: {game.attempts_left}\n"
        f"Отправляй буквы!"
    )


@dp.message(F.text == "📊 Мой счёт")
async def score(message: Message):
    player = storage.get_player(message.from_user.id)

    await message.answer(f"Твой счёт: {player.score}")


@dp.message()
async def handle_guess(message: Message):
    user_id = message.from_user.id

    if user_id not in games:
        await message.answer("Сначала начни игру 🎮")
        return

    game = games[user_id]
    text = message.text.lower()

    if len(text) != 1 or not text.isalpha():
        await message.answer("Отправь одну букву")
        return

    result = game.guess(text)

    if result == "already":
        await message.answer("Ты уже вводил эту букву")
        return

    if result == "wrong":
        msg = "❌ Неверно"
    else:
        msg = "✅ Есть такая буква"

    if game.is_won():
        player = storage.get_player(user_id)
        player.add_score(1)
        storage.update_player(player)

        del games[user_id]

        await message.answer(f"Ты выиграл! 🎉 Слово: {game.word}")
        return

    if game.is_lost():
        del games[user_id]
        await message.answer(f"Ты проиграл 😢 Слово было: {game.word}")
        return

    await message.answer(
        f"{msg}\n\n"
        f"Слово: {game.masked_word()}\n"
        f"Попытки: {game.attempts_left}"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())