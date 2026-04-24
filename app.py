"""
Rule-Based Chatbot Dashboard
==============================
A beginner-friendly Streamlit app that demonstrates a rule-based chatbot
using keyword matching — no machine learning involved!
"""

import streamlit as st
from chatbot import get_bot_response, detect_keyword
from analytics import update_analytics, get_analytics_summary

# ─────────────────────────────────────────────
# Page Configuration
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Rule-Based Chatbot",
    page_icon="🤖",
    layout="wide",
)

# ─────────────────────────────────────────────
# Custom CSS for a clean, modern look
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* Overall background */
    .stApp { background-color: #f0f4f8; }

    /* Chat bubble – user */
    .user-bubble {
        background: #4f8ef7;
        color: white;
        padding: 10px 16px;
        border-radius: 18px 18px 4px 18px;
        margin: 6px 0;
        max-width: 75%;
        margin-left: auto;
        font-size: 15px;
    }

    /* Chat bubble – bot */
    .bot-bubble {
        background: #ffffff;
        color: #1a1a2e;
        padding: 10px 16px;
        border-radius: 18px 18px 18px 4px;
        margin: 6px 0;
        max-width: 75%;
        border: 1px solid #e2e8f0;
        font-size: 15px;
    }

    /* Labels above bubbles */
    .label-user { text-align: right; font-size: 11px; color: #888; margin-bottom: 2px; }
    .label-bot  { text-align: left;  font-size: 11px; color: #888; margin-bottom: 2px; }

    /* Metric cards */
    div[data-testid="metric-container"] {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 12px;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] { background-color: #1a1a2e; color: white; }
    section[data-testid="stSidebar"] * { color: #e0e0e0 !important; }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 { color: #4f8ef7 !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Session State initialisation
# (Streamlit re-runs the script on every interaction;
#  session_state keeps variables alive between runs)
# ─────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []          # list of {"role": ..., "text": ...}

if "analytics" not in st.session_state:
    st.session_state.analytics = {
        "user_messages": 0,
        "bot_replies": 0,
        "keyword_counts": {},                   # tracks which keywords were detected
    }


# ─────────────────────────────────────────────
# Sidebar — Project Information
# ─────────────────────────────────────────────
with st.sidebar:
    st.title("🤖 ChatBot Info")
    st.markdown("---")

    st.subheader("📌 About This Project")
    st.write(
        "This is a **Rule-Based Chatbot** built with Python & Streamlit. "
        "It replies to your messages using simple keyword matching — no AI model needed!"
    )

    st.markdown("---")
    st.subheader("💡 Topics I Know About")
    topics = [
        ("👋", "Greetings"),
        ("🏫", "College"),
        ("🧠", "Artificial Intelligence"),
        ("📊", "Machine Learning"),
        ("🐍", "Python"),
        ("📁", "Project Help"),
        ("👋", "Goodbye"),
    ]
    for emoji, topic in topics:
        st.write(f"{emoji} {topic}")

    st.markdown("---")
    st.subheader("🛠️ Tech Stack")
    st.write("• Python 3.8+")
    st.write("• Streamlit")
    st.write("• Rule-Based Logic")

    st.markdown("---")
    st.subheader("👨‍💻 Developer")
    st.write("Built as a beginner AI project.")
    st.write("Version: **1.0.0**")


# ─────────────────────────────────────────────
# Main Layout — Two Columns
# ─────────────────────────────────────────────
chat_col, analytics_col = st.columns([2, 1], gap="large")


# ══════════════════════════════════════════════
# LEFT COLUMN — Chat Interface
# ══════════════════════════════════════════════
with chat_col:
    st.title("💬 Rule-Based Chatbot")
    st.caption("Type a message and press **Send** — the bot replies using keyword matching.")
    st.markdown("---")

    # ── Chat History Display ──────────────────
    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_history:
            # Friendly welcome message when no messages yet
            st.markdown("""
            <div style='text-align:center; padding: 40px; color: #999;'>
                🤖 Say hello to get started!<br>
                <small>Try: "hi", "tell me about Python", "what is AI?"</small>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Loop through every message in history and render it
            for message in st.session_state.chat_history:
                if message["role"] == "user":
                    # Right-aligned user bubble
                    st.markdown(f'<div class="label-user">You</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="user-bubble">🧑 {message["text"]}</div>', unsafe_allow_html=True)
                else:
                    # Left-aligned bot bubble
                    st.markdown(f'<div class="label-bot">Bot</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="bot-bubble">🤖 {message["text"]}</div>', unsafe_allow_html=True)

    st.markdown("")  # spacing

    # ── Input Area ───────────────────────────
    with st.form(key="chat_form", clear_on_submit=True):
        user_input = st.text_input(
            label="Your message",
            placeholder="e.g.  hi,  what is machine learning?,  help me with my project ...",
            label_visibility="collapsed",
        )
        send_btn = st.form_submit_button("Send 📨", use_container_width=True)

    # ── Process the message when Send is clicked ──
    if send_btn and user_input.strip():
        # 1. Save the user message
        st.session_state.chat_history.append({"role": "user", "text": user_input.strip()})

        # 2. Get the bot's reply
        bot_reply = get_bot_response(user_input.strip())

        # 3. Save the bot reply
        st.session_state.chat_history.append({"role": "bot", "text": bot_reply})

        # 4. Detect keyword and update analytics
        keyword = detect_keyword(user_input.strip())
        st.session_state.analytics = update_analytics(
            st.session_state.analytics, keyword
        )

        # 5. Rerun so the new messages appear immediately
        st.rerun()

    # ── Clear Chat Button ─────────────────────
    if st.session_state.chat_history:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()


# ══════════════════════════════════════════════
# RIGHT COLUMN — Analytics
# ══════════════════════════════════════════════
with analytics_col:
    st.title("📊 Analytics")
    st.caption("Live stats about this chat session.")
    st.markdown("---")

    summary = get_analytics_summary(st.session_state.analytics)

    # Three metric cards
    st.metric("💬 User Messages",  summary["user_messages"])
    st.metric("🤖 Bot Replies",    summary["bot_replies"])
    st.metric("🔑 Top Keyword",    summary["top_keyword"])

    st.markdown("---")
    st.subheader("🔑 Keyword Frequency")

    # Show a small bar chart if any keywords have been detected
    kw_counts = st.session_state.analytics["keyword_counts"]
    if kw_counts:
        # Display each keyword with a visual count bar
        for kw, count in sorted(kw_counts.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * count
            st.write(f"`{kw}` — {count}x  {bar}")
    else:
        st.info("No keywords detected yet. Start chatting!")

    st.markdown("---")
    st.caption("Stats reset when you refresh the page.")
