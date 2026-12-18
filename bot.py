import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

BOT_TOKEN = (
    os.getenv("TELEGRAM_BOT_TOKEN")
    or os.getenv("BOT_TOKEN")
    or "8926719176:AAEJQeiEpsRJ3vBb0zFpSEcT6tLkl7sLMF4"
)
LESSON_URL = "https://youtu.be/YM9yU4sAwK0?si=ppFftLKOpbvzT1vk"

LESSON_TEXT = (
    "⚡️ ДОСТУП К УРОКУ ТОЛЬКО 48 ЧАСОВ\n\n"
    "«Как с нуля выйти на монетизацию на зарубежном ютубе»\n\n"
    f"👉 СМОТРЕТЬ УРОК ({LESSON_URL})\n\n"
    "🤯 в этом уроке ты получишь концентрат опыта:\n\n"
    "—С чего начать на ютубе\n\n"
    "— Как выбрать нишу\n\n"
    "— как подключить монетизацию\n\n"
    "⚡️ этот урок — твоя точка входа в зарубежный ютуб\n\n"
    "но помни: урок открыт только на 48 часов, потом доступ закроется навсегда.\n\n"
    "изучай 👇"
)


def get_lesson_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👉 СМОТРЕТЬ УРОК", url=LESSON_URL)]
        ]
    )


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    @dp.message(CommandStart())
    async def cmd_start(message: Message) -> None:
        await message.answer(
            text=LESSON_TEXT,
            reply_markup=get_lesson_keyboard(),
            disable_web_page_preview=False,
        )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
