# WhatsApp Chat Analyser

Upload any WhatsApp chat export and get a full breakdown — message patterns, activity heatmaps, word clouds, emoji stats, and more.

---

## What it solves

WhatsApp's built-in stats show almost nothing useful. This tool turns a raw `.txt` chat export into a full analytics dashboard — who messages most, when conversations peak, what words and emojis dominate, and how activity has shifted over time. Works for both group chats and one-on-one conversations.

---

## Screenshot

> *Screenshot placeholder — upload panel on the left, stats dashboard on the right*

---

## Features

**Summary stats**
- Total messages, total words, media files shared, links shared

**User analysis** *(group chats)*
- Most active users — bar chart + percentage contribution table
- Per-user filtering — all analytics can be run for a single user or across the whole group

**Timeline analysis**
- Monthly timeline — message volume by month
- Daily timeline — message volume per day across the full chat history
- Most active day of the week
- Most active month of the year

**Language analysis**
- Word cloud — with 1,133 Hinglish stop words filtered (English + Hindi/Urdu transliterations)
- Top 20 most common words after stop word removal

**Emoji analysis**
- Top 20 emojis by frequency
- Emoji usage pie chart

---

## How it works

**Parsing (`preprocessor.py`):**  
Reads the raw `.txt` export using a regex pattern that matches WhatsApp's timestamp format (`MM/DD/YY, H:MM AM/PM - `). Splits the file into individual messages, extracts usernames from the `User: message` format, and builds a structured DataFrame with datetime components (year, month, day, hour, minute, day name) for time-series analysis.

**Analytics (`helper.py`):**  
All analytics functions accept a `selected_user` parameter — passing `'Overall'` runs analysis across all users; passing a username scopes it to that person. Stop words are loaded from `stop_hinglish.txt` (1,133 words covering both English and Hinglish) before generating word clouds and word frequency counts. URL extraction uses the `urlextract` library to count shared links accurately.

**UI (`app.py`):**  
Streamlit sidebar handles file upload and user selection. All charts are rendered with Matplotlib (font set to Segoe UI Emoji to render emoji characters correctly in plots).

---

## Tech stack

| Layer | Tool |
|---|---|
| UI | Streamlit |
| Data parsing | Python `re`, Pandas |
| Visualizations | Matplotlib |
| Word cloud | `wordcloud` library |
| Emoji analysis | `emoji` library |
| URL extraction | `urlextract` library |
| Stop words | Custom Hinglish list (1,133 words) |

---

## Run it locally

```bash
git clone https://github.com/huzefa10/whatsapp-chat-analyser.git
cd whatsapp-chat-analyser

pip install -r requirements.txt

streamlit run app.py
```

Then open `http://localhost:8501`.

**Exporting your chat from WhatsApp:**  
Open any chat → tap the three-dot menu → **More** → **Export chat** → **Without media** → save the `.txt` file → upload it in the app.

---

## Project structure

```
whatsapp-chat-analyser/
├── app.py                # Streamlit app — entry point
├── preprocessor.py       # Chat export parser (regex + DataFrame builder)
├── helper.py             # All analytics and visualization functions
├── stop_hinglish.txt     # 1,133 Hinglish stop words for filtering
└── requirements.txt      # Dependencies
```

---

## Future improvements

- Add an hourly heatmap (day × hour grid) to show exactly when conversations are most active
- Sentiment analysis per user over time
- Support for multiple date format variants (WhatsApp format differs by phone OS and region)
- Response time analysis — average time between messages per user
- Export analytics as a PDF report
