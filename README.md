# 262 Live Pub

One service: FastAPI serves the site and the chatbot.

## Run locally
    pip install -r requirements.txt
    uvicorn app:app --reload
Open http://localhost:8000

## Before going live
    python photos.py
Copies the photos off the old site. Do this before the domain moves, or the photos disappear with it.

## Render
New > Web Service > this repo.
- Build: `pip install -r requirements.txt`
- Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`

Environment variables for the AI chatbot (any OpenAI-compatible provider):
- `LLM_API_KEY`
- `LLM_BASE_URL`, the part before `/chat/completions`
- `LLM_MODEL`

Without them the chat still answers menu, price, hours and address questions with built-in rules.

## Change the menu or the facts
- `static/menu.js`: items and prices
- `static/facts.js`: music days, age rule, reservations, food, payment

The page and the chatbot both read these files.

## Test the chatbot
    python test_bot.py https://your-site.onrender.com
Asks 20 questions and marks suspicious answers with CHECK. Read all of them yourself too.

`/menu` opens straight at the menu, so the old site's /menu links and QR codes keep working once the domain points here.

## Fonts
`cut.woff2` is a hand-cut redraw of Anton; the text face is Barlow Semi Condensed. Both are under the SIL Open Font License, free for commercial use.
