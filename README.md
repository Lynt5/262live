# 262 Live Pub

Website and chatbot for 262 Live Pub, a live music bar in İzmit, Turkey.

![Two cocktail glasses clink, spin and land as the 2s in 262](docs/opening.gif)

## What it does

- **Opening animation.** Two glasses clink, then change shape in mid-air and land as the two 2s of the bar's name. It is drawn as SVG and moved with plain JavaScript, with no animation library.
- **Menu.** 63 items with prices, laid out for phones. `/menu` opens straight at the menu, for QR codes on the tables.
- **Chatbot.** Answers questions about prices, music nights, hours and house rules in Turkish or English.

![The chatbot answering questions about music nights and prices](docs/chat.jpg)

## How the chatbot works

The browser sends the conversation to a FastAPI endpoint, which adds the bar's facts and calls a language model.

- **No RAG, on purpose.** The menu and all the facts are only a few thousand characters, so they go into every request. There is no retrieval step to miss a price.
- **One source of truth.** The page and the bot both read `static/menu.js` and `static/facts.js`.
- **It knows the date.** The server adds the current night in Turkish time, so "is there music tonight?" gets a real answer. Until 03:00 it still counts as the previous night.
- **It still works without the model.** If the API is down or has no key, rules in the browser answer the common questions.
- **Limits.** It is instructed not to invent discounts, take bookings, call a drink safe for an allergy, or help under-18s choose alcohol. Requests are rate-limited per visitor.
- **Tests.** `test_bot.py` asks a running site 22 questions and marks suspicious answers.

## Run it

    pip install -r requirements.txt
    uvicorn app:app --reload

Open http://localhost:8000. The AI needs three environment variables:

| Variable | Example |
|---|---|
| `LLM_API_KEY` | your key |
| `LLM_BASE_URL` | `https://api.anthropic.com/v1` |
| `LLM_MODEL` | `claude-haiku-5-5` |

Test a running site with the AI switched on:

    python test_bot.py http://localhost:8000

## Deploy

On Render, choose New > Blueprint and pick this repo. `render.yaml` sets everything except `LLM_API_KEY`, which Render asks for.

## Files

- `app.py`: server and chat endpoint
- `static/index.html`: the page, the animation and the offline chat rules
- `static/menu.js`: items, prices and ingredients
- `static/facts.js`: music nights, entry, age rule, reservations, payment
- `test_bot.py`: chatbot test

## Credits

Photos belong to 262 Live Pub. The heading font is a hand-cut redraw of Anton, and the text font is Barlow Semi Condensed; both are under the SIL Open Font License.
