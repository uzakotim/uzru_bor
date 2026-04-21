import json
import requests
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.getenv("M_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("M_GEMINI_API_KEY")

@app.route("/", methods=["POST"])
def webhook():
    update = request.get_json()

    # Ignore non-message updates
    if not update or "message" not in update:
        return jsonify({"status": "ignored"}), 200

    chat_id = update["message"]["chat"]["id"]
    user_text = update["message"].get("text", "")

    # Call Gemini API
    gemini_url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        "gemma-3-27b-it:generateContent"
    )
    payload = {
        "contents": [{"parts": [{"text": user_text}]}],
        "system_instruction": {"parts": [{"text": """
        You are a professional translator between Uzbek and Russian.
        If text in Russian translate to Uzbek.
        If text in Uzbek translate to Russian.
        If text in other language, respond that you only understand Uzbek and Russian.
        Return only translation.
        """}]}
    }
    try:
        response = requests.post(
            gemini_url,
            params={"key": GEMINI_API_KEY},
            json=payload
        ).json()
        reply = response["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        reply = "Sorry, I couldn't generate a response."

    # Send message back to Telegram
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": reply
            }
        )
    except Exception as e:
        print(f"Error sending message: {e}")

    return jsonify({"status": "ok"}), 200