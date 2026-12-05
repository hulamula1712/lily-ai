from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__)
CORS(app)

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)

@app.route("/")
def home():
    return "Lily AI is running!"

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json.get("message", "")

    if not message:
        return jsonify({"error": "Message is empty"}), 400

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=message
    )

    return jsonify({"reply": response.output_text})

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
