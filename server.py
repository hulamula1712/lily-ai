from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
import os

app = Flask(__name__)
CORS(app)

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(
    api_key=api_key,
    http_options={"timeout": 30000}
) if api_key else None

@app.route("/")
def home():
    return "Lily AI is running!"

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "Gemini API key is missing"}), 500

    message = request.json.get("message", "")

    if not message:
        return jsonify({"error": "Message is empty"}), 400

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=f"""
You are Lily, a smart, professional, friendly personal AI assistant.
Your name is Lily.
Always introduce yourself as Lily when asked your name.
Be helpful, polite, clear, and concise.
Never say you are a different AI assistant.

User message: {message}
"""
        )

        return jsonify({"reply": response.text})

    except Exception:
        return jsonify({"error": "Lily couldn't respond. Please try again."}), 500

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
