import json
import requests
import os

BOT_TOKEN = os.getenv("M_BOT_TOKEN")
# GEMINI_API_KEY = os.getenv("M_GEMINI_API_KEY")

def handler(request):
    update = request.json()

    # Ignore non-message updates
    if "message" not in update:
        return {"statusCode": 200}

    chat_id = update["message"]["chat"]["id"]
    user_text = update["message"]["text"]

    # # Call Gemini API
    # gemini_url = (
    #     "https://generativelanguage.googleapis.com/v1beta/models/"
    #     "gemini-1.5-flash:generateContent"
    # )

    # payload = {
    #     "contents": [
    #         {
    #             "parts": [{"text": user_text}]
    #         }
    #     ]
    # }

    # response = requests.post(
    #     gemini_url,
    #     params={"key": GEMINI_API_KEY},
    #     json=payload
    # ).json()

    # try:
    #     reply = response["candidates"][0]["content"]["parts"][0]["text"]
    # except:
    #     reply = "Sorry, I couldn't generate a response."

    # Send message back to Telegram
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": "Hello"
        }
    )

    return {"statusCode": 200}