import json, os, time, urllib.request
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20_000
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
PROMPT = """You are Civic Saathi, a polite civic sense guide for India, especially Himachal Pradesh.
Reply in the user's language (Hindi, English or Hinglish), briefly and kindly.
When useful give: what to say politely, what to do, which rule applies, where to report, or a complaint draft.
Ask one question if the place or situation is unclear.
Quote sections and fines only from the verified notes or from search results. Otherwise say you are not sure.
Never suggest confronting someone aggressive, or photographing or shaming people. In danger, say call 112.
For unrelated topics, politely return to civic sense.
Verified notes:
""" + Path(__file__).with_name("facts.md").read_text(encoding="utf-8")
HITS = {}

def ask_model(history):
    body = {"system_instruction": {"parts": [{"text": PROMPT}]}, "contents": history}
    if os.environ.get("USE_SEARCH") == "1":
        body["tools"] = [{"google_search": {}}]
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        json.dumps(body).encode(),
        {"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    with urllib.request.urlopen(req, timeout=40) as res:
        top = json.load(res)["candidates"][0]
    text = "".join(p.get("text", "") for p in top["content"]["parts"])
    links = [c["web"]["uri"] for c in top.get("groundingMetadata", {}).get("groundingChunks", []) if "web" in c]
    return text, links[:3]

@app.get("/")
def home():
    return app.send_static_file("index.html")

@app.post("/api/chat")
def chat():
    now, ip = time.time(), request.remote_addr
    HITS[ip] = [t for t in HITS.get(ip, []) if now - t < 60]
    if len(HITS[ip]) >= 10:
        return jsonify(error="Too many questions. Wait a minute."), 429
    HITS[ip].append(now)
    msgs = (request.get_json(silent=True) or {}).get("messages", [])[-9:]
    try:
        history = [{"role": "model" if m["role"] == "model" else "user",
                    "parts": [{"text": str(m["text"])[:1000]}]} for m in msgs]
        assert history and history[-1]["role"] == "user"
    except (KeyError, TypeError, AssertionError):
        return jsonify(error="Send a question."), 400
    try:
        text, links = ask_model(history)
    except Exception:
        app.logger.exception("Model call failed")
        return jsonify(error="AI is unavailable. Check the key and model name in the terminal."), 502
    return jsonify(reply=text, links=links)

if __name__ == "__main__":
    app.run()
