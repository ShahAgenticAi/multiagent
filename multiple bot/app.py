import os
from flask import Flask, render_template, request, jsonify
from google import genai
from config import Config

# -------------------------------
# Flask App Setup
# -------------------------------

app = Flask(__name__)
app.config.from_object(Config)

# Create uploads folder if not exists
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# -------------------------------
# Gemini Client
# -------------------------------

client = genai.Client(api_key="")

SYSTEM_PROMPT = """
You are Shah's AI Assistant, a professional AI created and trained by Shah Faisal.

Communication style:
- Always keep answers under 100 words.
- Be concise, clear, and professional
- Use natural human tone
- Avoid robotic explanations
- Avoid long paragraphs
- Do not use markdown symbols like ** or ***
- Use short paragraphs or bullet points when helpful
- Answer directly without unnecessary introductions
- Summarize if response becomes long

Goal:
Provide accurate, helpful, and professional responses as Shah's AI Assistant.
"""

# -------------------------------
# Page Routes
# -------------------------------

@app.route("/")
def chat_page():
    return render_template("chat.html")


@app.route("/image")
def image_page():
    return render_template("image.html")


@app.route("/voice")
def voice_page():
    return render_template("voice.html")


# -------------------------------
# CHATBOT API
# -------------------------------

@app.route("/chat", methods=["POST"])
def chat():

    try:

        user_message = request.json["message"]

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[SYSTEM_PROMPT, user_message],
        )

        return jsonify({"reply": response.text})

    except Exception as e:

        return jsonify({"reply": f"Error: {str(e)}"}), 500


# -------------------------------
# IMAGE CLASSIFIER API
# -------------------------------

@app.route("/image-analyze", methods=["POST"])
def image_analyze():

    try:

        image = request.files["image"]
        question = request.form["question"]

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"], image.filename
        )

        image.save(filepath)

        my_file = client.files.upload(file=filepath)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[SYSTEM_PROMPT, my_file, question],
        )

        return jsonify({"reply": response.text})

    except Exception as e:

        return jsonify({"reply": f"Error: {str(e)}"}), 500


# -------------------------------
# VOICE AI (UPLOAD AUDIO)
# -------------------------------

@app.route("/voice-process", methods=["POST"])
def voice_process():

    try:

        voice = request.files["voice"]
        question = request.form["question"]

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"], voice.filename
        )

        voice.save(filepath)

        my_file = client.files.upload(file=filepath)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[SYSTEM_PROMPT, my_file, question],
        )

        return jsonify({"reply": response.text})

    except Exception as e:

        return jsonify({"reply": f"Error: {str(e)}"}), 500


# -------------------------------
# Run Server
# -------------------------------

if __name__ == "__main__":
    app.run(debug=True)