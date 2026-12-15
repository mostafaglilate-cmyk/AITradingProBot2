import os
import time
import json
import urllib.request
import urllib.parse

TOKEN = os.environ.get("BOT_TOKEN", "").strip()

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

API = f"https://api.telegram.org/bot{TOKEN}/"


def telegram(method, data=None):
    payload = urllib.parse.urlencode(data or {}).encode()
    request = urllib.request.Request(
        API + method,
        data=payload
    )

    with urllib.request.urlopen(request, timeout=40) as response:
        result = json.loads(response.read())

    if not result.get("ok"):
        raise RuntimeError(str(result))

    return result


def send_message(chat_id, text):
    telegram("sendMessage", {
        "chat_id": chat_id,
        "text": text
    })


def main():
    offset = 0

    print("AI Trading Pro Bot is running")

    while True:
        try:
            result = telegram("getUpdates", {
                "offset": offset,
                "timeout": 25
            })

            for update in result.get("result", []):
                offset = update["update_id"] + 1

                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                text = message.get("text", "").strip()

                if not chat_id:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "Welcome to AI Trading Pro Bot!\n\n"
                        "Commands:\n"
                        "/start - Start bot\n"
                        "/help - Help\n"
                        "/signal - Signal status\n"
                        "/status - Bot status"
                    )

                elif text == "/help":
                    send_message(
                        chat_id,
                        "AI Trading Pro Bot\n"
                        "Use /signal to check signal availability."
                    )

                elif text == "/signal":
                    send_message(
                        chat_id,
                        "No verified live trading signal is available yet.\n"
                        "Please do not open a trade based on an unverified signal."
                    )

                elif text == "/status":
                    send_message(
                        chat_id,
                        "Bot is online and responding."
                    )

        except Exception as error:
            print("Error:", error)
            time.sleep(5)


if __name__ == "__main__":
    main()
