
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
import os

app = Flask(__name__)
CORS(app)

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

@app.route("/")
def home():
    return "Lily AI is running!"

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "Gemini API key is missing"}), 500

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    memory = data.get("memory", [])

memory_text = "\n".join(
    f"{item['role']}: {item['text']}"
    for item in memory[-20:]
)

    if not message:
        return jsonify({"error": "Message is empty"}), 400

    try:
        response = client.models.generate_content(
           model="gemini-3.5-flash-lite",
            contents=f"""
Previous conversation:
{memory_text}

You are Lily, a smart, professional and friendly AI assistant.
Your name is Lily.
Always identify yourself as Lily when asked your name.
Be helpful, polite and concise.

User message: {message}
"""
You are Lily, a smart, professional and friendly AI assistant.
Your name is Lily.
Always identify yourself as Lily when asked your name.
Be helpful, polite and concise.

User message: {message}
"""
        )

        return jsonify({"reply": response.text})

    except Exception:
        app.logger.exception("Gemini request failed")
        return jsonify({
            "error": "Lily couldn't respond. Please try again."
        }), 500

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
