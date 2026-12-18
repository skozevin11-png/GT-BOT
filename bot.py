import requests

BOT_TOKEN = "8926719176:AAEJQeiEpsRJ3vBb0zFpSEcT6tLkl7sLMF4"
CHAT_ID = "@ваш_канал_или_id"  # например, -1001234567890
VIDEO_URL = "https://youtu.be/YM9yU4sAwK0?si=ppFftLKOpbvzT1vk"

text = (
    "⚡ <b>ДОСТУП К УРОКУ ТОЛЬКО 48 ЧАСОВ</b>\n"
    "«Как с нуля выйти на монетизацию на зарубежном ютубе»\n\n"
    f'👉 <a href="{VIDEO_URL}"><b>СМОТРЕТЬ УРОК</b></a>\n\n'
    "🤯 в этом уроке ты получишь концентрат опыта:\n\n"
    "<blockquote>"
    "—С чего начать на ютубе\n"
    "— Как выбрать нишу\n"
    "— как подключить монетизацию"
    "</blockquote>\n\n"
    "⚡ этот урок — твоя точка входа в зарубежный ютуб\n\n"
    "<b>но помни: урок открыт только на 48 часов</b>, потом доступ закроется навсегда.\n\n"
    "изучай 👇"
)

payload = {
    "chat_id": CHAT_ID,
    "text": text,
    "parse_mode": "HTML",
    "link_preview_options": {"is_disabled": True},
    "reply_markup": {
        "inline_keyboard": [
            [{"text": "Смотреть урок", "url": VIDEO_URL}]
        ]
    },
}

response = requests.post(
    f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
    json=payload,
    timeout=15,
)
response.raise_for_status()
print("Пост отправлен:", response.json())
