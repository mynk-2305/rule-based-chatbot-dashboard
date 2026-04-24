# 🤖 Rule-Based Chatbot Dashboard

A beginner-friendly Python project that demonstrates a **rule-based chatbot** built
with [Streamlit](https://streamlit.io/). No machine learning — just clean keyword
matching logic with a polished dashboard UI.

---

## 📁 Folder Structure

```
chatbot_dashboard/
│
├── app.py            ← Main Streamlit app (run this)
├── chatbot.py        ← All chatbot rules & keyword logic
├── analytics.py      ← Session analytics tracking
├── requirements.txt  ← Python dependencies
└── README.md         ← This file
```

---

## 💡 Features

| Feature | Details |
|---|---|
| Rule-Based Replies | Keyword matching across 7 topic categories |
| Chat History | Scrollable conversation view with styled bubbles |
| Sidebar Info | Project details & supported topics |
| Live Analytics | Message counts + top keyword detection |
| No ML Required | Pure Python logic — great for beginners! |

---

## 🤖 Supported Topics

| Keyword Trigger | Example Phrases |
|---|---|
| 👋 Greetings | "hi", "hello", "good morning" |
| 🏫 College | "exam", "assignment", "semester" |
| 🧠 AI | "artificial intelligence", "neural network" |
| 📊 Machine Learning | "ml", "supervised learning", "dataset" |
| 🐍 Python | "python", "pip", "pandas", "streamlit" |
| 📁 Project Help | "project idea", "build", "hackathon" |
| 👋 Goodbye | "bye", "see you", "take care" |

---

## 🚀 How to Run — Step by Step

### Step 1 — Make sure Python is installed
```bash
python --version
# Should show Python 3.8 or higher
```

### Step 2 — (Optional) Create a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the app
```bash
streamlit run app.py
```

### Step 5 — Open in browser
Streamlit will automatically open `http://localhost:8501` in your browser.
If it doesn't, copy-paste the URL shown in the terminal.

---

## 🗂️ How the Code Works

```
User types a message
        ↓
app.py collects the input
        ↓
chatbot.py → detect_keyword()   ← converts to lowercase, checks keywords
        ↓
chatbot.py → get_bot_response() ← picks a random reply for the matched topic
        ↓
analytics.py → update_analytics() ← increments counters
        ↓
app.py displays the reply + updates analytics panel
```

---

## 🛠️ Extending the Bot

To **add a new topic**, open `chatbot.py` and add a new entry to `RULES`:

```python
"sports": {
    "keywords": ["cricket", "football", "ipl", "match", "player"],
    "responses": [
        "Sports are great! Who's your favourite cricket team? 🏏",
        "The IPL is exciting this season! Do you follow it?",
    ],
},
```

That's it — no other file needs to change!

---

## 📦 Requirements

- Python 3.8+
- streamlit 1.35.0

---

## 👨‍💻 Built By

This project was built as a beginner AI minor project.
Feel free to fork, extend, and make it your own!
