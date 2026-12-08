
import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

# Завантаження змінних із файлу .env
load_dotenv()

# Отримання токена
TOKEN = os.getenv("BOT_TOKEN")

# Створення бота та диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()


# Обробка команди /start
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Привіт! Я Echo Bot. Напиши мені щось!")


# Повторення повідомлень користувача
@dp.message()
async def echo(message: types.Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.copy_to(message.chat.id)


# Головна функція
async def main():
    await dp.start_polling(bot)


# Точка входу
if __name__ == "__main__":
    asyncio.run(main())
