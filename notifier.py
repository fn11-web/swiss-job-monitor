import os
import requests
from dotenv import load_dotenv

load_dotenv()

def send_telegram_message(text: str, timeout: int = 10) -> bool:
    """Sends a text message via Telegram Bot API."""
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("Warning: Telegram credentials missing in .env file.")
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "disable_web_page_preview": True,
    }

    response = requests.post(url, json=payload, timeout=timeout)
    response.raise_for_status()
    return True