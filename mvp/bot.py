import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, WebAppInfo
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")
MINI_APP_URL = (os.getenv("MINI_APP_URL") or "").strip()
# Accept a copied value containing an accidental escape before ://.
MINI_APP_URL = MINI_APP_URL.replace("\\://", "://").rstrip("\\").strip()

if not BOT_TOKEN:
    raise RuntimeError("В .env не задан BOT_TOKEN")

if not MINI_APP_URL or not MINI_APP_URL.startswith("https://"):
    raise RuntimeError(
        "В файле .env укажи MINI_APP_URL=https://.../app "
        "(изменение .env.example не задаёт настройки бота)"
    )

dispatcher = Dispatcher()


@dispatcher.message(CommandStart())
async def start(message: Message) -> None:
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть Check Splitter",
                    web_app=WebAppInfo(url=MINI_APP_URL),
                )
            ]
        ]
    )

    await message.answer(
        "Привет! Нажми кнопку, чтобы открыть Check Splitter.",
        reply_markup=keyboard,
    )


async def main() -> None:
    async with Bot(token=BOT_TOKEN) as bot:
        await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
