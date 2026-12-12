"""Монетизация Telegram-бота — bot.py (aiogram 3 + MGRAM). Run: BOT_TOKEN=... MGRAM_API_KEY=... python bot.py"""
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from mgram_gate import MgramClient, MgramGate

bot = Bot(os.environ["BOT_TOKEN"])
dp = Dispatcher()
# ключ: @mgram → Мои ресурсы → бот → Задания API пользователям бота → Ключ API заданий и документация
mgram = MgramClient(os.environ["MGRAM_API_KEY"])
gate = MgramGate(mgram)
gate.setup(dp)  # задания спонсоров перед ответом


@dp.message(CommandStart())
async def start(message: Message) -> None:
    await message.answer("Привет! Пришлите ссылку — я всё сделаю.")


@dp.message(F.text)
async def handle(message: Message) -> None:
    await message.answer(f"Готово: {message.text}")
    await gate.show_ad(message)  # показ рекламы после полезного ответа


async def main() -> None:
    try:
        await dp.start_polling(bot)
    finally:
        await mgram.close()


if __name__ == "__main__":
    asyncio.run(main())
