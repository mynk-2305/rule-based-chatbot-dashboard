"""
chatbot.py
===========
Contains all the rules and keyword-matching logic for the chatbot.
This is a RULE-BASED approach — no machine learning is used.

How it works:
  1. The user's message is converted to lowercase.
  2. We check if any keyword from our rules exists in the message.
  3. If a match is found, we return the corresponding reply.
  4. If no match is found, we return a default "I don't understand" reply.
"""

import random  # used to pick a random reply from a list (more natural feel)


# ─────────────────────────────────────────────────────────────────────────────
# RULES DICTIONARY
# Each key   → a topic/category label
# "keywords" → list of words that trigger this rule
# "responses"→ list of possible replies (one is picked at random)
# ─────────────────────────────────────────────────────────────────────────────
RULES = {
    "greeting": {
        "keywords": ["hi", "hello", "hey", "howdy", "good morning", "good evening",
                     "good afternoon", "greetings", "sup", "what's up"],
        "responses": [
            "Hello! 👋 I'm your rule-based chatbot. How can I help you today?",
            "Hey there! 😊 Ask me anything about AI, Python, ML, or your college project!",
            "Hi! Great to see you. What topic would you like to explore?",
        ],
    },

    "college": {
        "keywords": ["college", "university", "campus", "semester", "exam", "assignment",
                     "degree", "course", "faculty", "lecture", "study", "student", "class"],
        "responses": [
            "College life is exciting! 🏫 Are you working on a project or preparing for exams?",
            "Great question! In college, building projects is the best way to learn. What subject are you studying?",
            "College assignments can be tough, but practice makes perfect! What do you need help with?",
        ],
    },

    "ai": {
        "keywords": ["artificial intelligence", "ai", "chatgpt", "llm", "language model",
                     "neural network", "deep learning", "nlp", "natural language"],
        "responses": [
            "Artificial Intelligence (AI) 🧠 is the simulation of human intelligence in machines. It includes ML, NLP, robotics, and more!",
            "AI is fascinating! It powers chatbots (like me!), image recognition, self-driving cars, and much more.",
            "AI is a broad field. Key areas include Machine Learning, Deep Learning, NLP, and Computer Vision. Which interests you?",
        ],
    },

    "ml": {
        "keywords": ["machine learning", "ml", "supervised", "unsupervised", "reinforcement",
                     "classification", "regression", "clustering", "model training", "dataset",
                     "training data", "algorithm", "scikit", "sklearn", "tensorflow", "pytorch"],
        "responses": [
            "Machine Learning 📊 lets computers learn from data without being explicitly programmed. Algorithms like Decision Trees and Neural Nets are popular!",
            "ML has three main types: Supervised (labelled data), Unsupervised (unlabelled data), and Reinforcement Learning (reward-based). Cool, right?",
            "Popular ML libraries include Scikit-learn, TensorFlow, and PyTorch. Start with Scikit-learn if you're a beginner!",
        ],
    },

    "python": {
        "keywords": ["python", "pip", "django", "flask", "pandas", "numpy", "matplotlib",
                     "streamlit", "jupyter", "notebook", "script", "coding", "programming", "code"],
        "responses": [
            "Python 🐍 is one of the most beginner-friendly programming languages. It's great for AI, web dev, data science, and automation!",
            "Python is awesome! Key libraries: NumPy (math), Pandas (data), Matplotlib (charts), Streamlit (dashboards). Which are you using?",
            "To install Python packages, use: `pip install package-name`. For example: `pip install streamlit`. Happy coding!",
        ],
    },

    "project_help": {
        "keywords": ["project", "help", "idea", "suggest", "build", "create", "develop",
                     "mini project", "final year", "capstone", "hackathon", "portfolio"],
        "responses": [
            "Need a project idea? 💡 Here are some: To-Do App, Weather Dashboard, Chatbot (like me!), Expense Tracker, or a Quiz App using Python!",
            "For a beginner AI project, try: a rule-based chatbot, sentiment analyser, or an image classifier using a pre-trained model!",
            "Great project ideas for college: Student Grade Predictor (ML), News Summariser (NLP), or a Face Detection App (OpenCV)!",
        ],
    },

    "goodbye": {
        "keywords": ["bye", "goodbye", "see you", "later", "take care", "quit", "exit",
                     "farewell", "cya", "good night"],
        "responses": [
            "Goodbye! 👋 It was nice chatting with you. Come back anytime!",
            "See you later! 😊 Keep coding and learning. You're doing great!",
            "Take care! 🚀 Feel free to return whenever you have more questions!",
        ],
    },
}


# ─────────────────────────────────────────────────────────────────────────────
# Default response when no keyword matches
# ─────────────────────────────────────────────────────────────────────────────
DEFAULT_RESPONSES = [
    "Hmm, I'm not sure about that. 🤔 Try asking about AI, ML, Python, college, or project ideas!",
    "I didn't quite catch that. Could you rephrase? I know about: Greetings, AI, ML, Python, College, and Projects.",
    "That's outside my knowledge for now! 😅 Ask me about AI, Machine Learning, Python, or your college project.",
]


def detect_keyword(user_message: str) -> str:
    """
    Checks the user's message against all rules and returns
    the matched topic name (e.g. 'python'), or 'unknown' if no match.

    Parameters:
        user_message (str): The raw text typed by the user.

    Returns:
        str: The matched topic key or 'unknown'.
    """
    message_lower = user_message.lower()  # convert to lowercase for comparison

    for topic, rule in RULES.items():
        for keyword in rule["keywords"]:
            if keyword in message_lower:
                return topic  # return the topic name on first match

    return "unknown"  # no keyword matched


def get_bot_response(user_message: str) -> str:
    """
    Takes the user's message, finds the best matching rule,
    and returns a reply string.

    Parameters:
        user_message (str): The raw text typed by the user.

    Returns:
        str: The chatbot's reply.
    """
    topic = detect_keyword(user_message)

    if topic == "unknown":
        # Pick a random default reply
        return random.choice(DEFAULT_RESPONSES)

    # Pick a random reply from the matched topic's response list
    return random.choice(RULES[topic]["responses"])
