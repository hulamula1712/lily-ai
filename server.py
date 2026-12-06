
import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "Gemini API key is missing"}), 500

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()
    memory = data.get("memory", [])

    memory_text = "\n".join(
        f"{item.get('role', 'user')}: {item.get('text', '')}"
        for item in memory[-20:]
        if isinstance(item, dict)
    )

    if not message:
        return jsonify({"error": "Message is empty"}), 400

    try:
        prompt = f"""
You are Lily, a smart, professional and friendly AI assistant.
Your name is Lily.
Always identify yourself as Lily when asked your name.
Be helpful, polite and concise.

Previous conversation:
{memory_text}

User message: {message}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return jsonify({"reply": response.text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
