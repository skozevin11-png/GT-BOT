import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    LinkPreviewOptions,
    Message,
)

BOT_TOKEN = (
    os.getenv("TELEGRAM_BOT_TOKEN")
    or os.getenv("BOT_TOKEN")
    or "8926719176:AAFlVNwE7Hr1Lj-9suEmegs2vcUqgC5ES_A"
)
LESSON_URL = "https://youtu.be/YM9yU4sAwK0?si=ppFftLKOpbvzT1vk"

LESSON_TEXT = (
    "<b>⚡️ ДОСТУП К УРОКУ ТОЛЬКО 48 ЧАСОВ</b>\n\n"
    "«Как с нуля выйти на монетизацию на зарубежном ютубе»\n\n"
    f'<a href="{LESSON_URL}">👉 СМОТРЕТЬ УРОК</a>\n\n'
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
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    @dp.message(CommandStart())
    async def cmd_start(message: Message) -> None:
        await message.answer(
            text=LESSON_TEXT,
            reply_markup=get_lesson_keyboard(),
            link_preview_options=LinkPreviewOptions(is_disabled=True),
        )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())


if __name__ == "__main__":
    asyncio.run(main())
