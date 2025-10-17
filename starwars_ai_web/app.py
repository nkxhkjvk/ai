from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

OPENAI_API_KEY = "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"  # <-- Put your API key

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_msg = data.get("message")
    character = data.get("character", "Luke")

    # System prompt depending on character
    if character == "Luke":
        system_prompt = "You are Luke Skywalker. Calm, wise, heroic, optimistic. Give guidance and Jedi-style advice."
    else:
        system_prompt = "You are Darth Vader. Dark, commanding, intimidating, threatening style."

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_msg}
        ],
        "max_tokens": 200
    }

    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}

    try:
        resp = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
        resp.raise_for_status()
        reply = resp.json()['choices'][0]['message']['content']
    except Exception as e:
        # If API fails, fallback
        reply = f"The Force is disturbed. Could not respond. ({str(e)})"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
