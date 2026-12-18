import os
import time
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN") or "8926719176:AAEJQeiEpsRJ3vBb0zFpSEcT6tLkl7sLMF4"
VIDEO_URL = "https://youtu.be/YM9yU4sAwK0?si=ppFftLKOpbvzT1vk"
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

TEXT = (
    "⚡ <b>ДОСТУП К УРОКУ ТОЛЬКО 48 ЧАСОВ</b>\n"
    "<b>«Как с нуля выйти на монетизацию на зарубежном ютубе»</b>\n\n"
    f'👉 <a href="{VIDEO_URL}"><b>СМОТРЕТЬ УРОК</b></a>\n\n'
    "🤯 <b>в этом уроке ты получишь концентрат опыта:</b>\n\n"
    "<blockquote>"
    "— С чего начать на ютубе\n"
    "— Как выбрать нишу\n"
    "— Как подключить монетизацию"
    "</blockquote>\n\n"
    "⚡ <b>этот урок — твоя точка входа в зарубежный ютуб</b>\n\n"
    "<b>но помни: урок открыт только на 48 часов</b>, потом доступ закроется навсегда.\n\n"
    "<b>изучай 👇</b>"
)

REPLY_MARKUP = {
    "inline_keyboard": [
        [{"text": "СМОТРЕТЬ УРОК", "url": VIDEO_URL}]
    ]
}


def delete_webhook_if_set() -> None:
    try:
        res = requests.post(
            f"{API_URL}/deleteWebhook",
            json={"drop_pending_updates": False},
            timeout=15,
        )
        print("deleteWebhook:", res.status_code, res.text)
    except Exception as exc:
        print("deleteWebhook error:", exc)


def send_lesson(chat_id: int) -> None:
    payload = {
        "chat_id": chat_id,
        "text": TEXT,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
        "link_preview_options": {"is_disabled": True},
        "reply_markup": REPLY_MARKUP,
    }
    response = requests.post(f"{API_URL}/sendMessage", json=payload, timeout=15)
    print("sendMessage:", response.status_code, response.text)
    response.raise_for_status()


def main() -> None:
    delete_webhook_if_set()
    offset = None
    print("Бот запущен и ждёт /start...", flush=True)

    while True:
        params = {"timeout": 30, "allowed_updates": ["message"]}
        if offset is not None:
            params["offset"] = offset

        try:
            res = requests.get(f"{API_URL}/getUpdates", params=params, timeout=40)
            if res.status_code != 200:
                print("getUpdates error:", res.status_code, res.text, flush=True)
                time.sleep(5)
                continue

            data = res.json()
            updates = data.get("result", [])

            for update in updates:
                print("UPDATE:", update, flush=True)
                offset = update["update_id"] + 1

                message = update.get("message")
                if not message:
                    continue

                text = (message.get("text") or "").strip()
                if text == "/start" or text.startswith("/start "):
                    chat_id = message["chat"]["id"]
                    send_lesson(chat_id)
        except Exception as exc:
            print("Loop error:", repr(exc), flush=True)
            time.sleep(3)


if __name__ == "__main__":
    main()
