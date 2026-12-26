# Civic Saathi 🌿

> Your polite guide to civic sense, in Hindi, English and Hinglish.

| Home | Chat |
|---|---|
| <img src="screenshots/home.png" width="300" alt="Home screen"> | <img src="screenshots/chat.png" width="300" alt="Chat screen"> |

*Screens captured locally. The chat shows a sample answer, not real AI output.*

## The problem
People often want to stop littering or spitting but don't know what to say or where to report it.

## Features
- Polite words to use, safe next steps and complaint drafts
- Local notes for Himachal Pradesh
- Hindi and English voice input and read-aloud (browser dependent)

## Tech
HTML, JavaScript, Python, Flask, Gemini API

## How it works
Browser → Flask → Gemini. A civic prompt and `facts.md` guide the answers.

## Run
1. Install Python 3.10+ and create an API key in Google AI Studio.
2. `python -m pip install -r requirements.txt`
3. Set the key:
   - Windows PowerShell: `$env:GEMINI_API_KEY="your-key"`
   - macOS/Linux: `export GEMINI_API_KEY="your-key"`
4. `python app.py`, then open http://127.0.0.1:5000

Optional: `USE_SEARCH=1` adds Google Search sources (may cost extra). `GEMINI_MODEL` changes the model.

## Test
`python -m pytest`

## Privacy and limits
Questions are sent to Google, so don't enter personal details. Voice input may use the browser's speech service. AI can be wrong; this is not legal advice.

## Roadmap
Verified local contacts, answer-quality tests, live demo.
