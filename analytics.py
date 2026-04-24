"""
analytics.py
=============
Handles all analytics tracking for the chatbot session.

Tracks:
  - Total user messages sent
  - Total bot replies sent
  - How many times each keyword category was matched
  - Which keyword is the most common (top keyword)
"""


def update_analytics(analytics: dict, detected_keyword: str) -> dict:
    """
    Updates the analytics dictionary after each message exchange.

    Parameters:
        analytics       (dict): The current analytics state from session.
        detected_keyword (str): The topic/keyword detected in the user's message.

    Returns:
        dict: The updated analytics dictionary.
    """
    # Each user message = 1 user message + 1 bot reply
    analytics["user_messages"] += 1
    analytics["bot_replies"] += 1

    # Track keyword frequency (ignore 'unknown' hits)
    if detected_keyword != "unknown":
        if detected_keyword not in analytics["keyword_counts"]:
            analytics["keyword_counts"][detected_keyword] = 0  # initialise to 0
        analytics["keyword_counts"][detected_keyword] += 1

    return analytics


def get_analytics_summary(analytics: dict) -> dict:
    """
    Builds a human-readable summary from the raw analytics data.

    Parameters:
        analytics (dict): The raw analytics dictionary.

    Returns:
        dict: A summary with formatted strings ready for display.
    """
    kw_counts = analytics["keyword_counts"]

    # Find the most common keyword (or show a placeholder if none yet)
    if kw_counts:
        top_keyword = max(kw_counts, key=kw_counts.get)   # key with highest value
        top_keyword = top_keyword.replace("_", " ").title()  # format nicely
    else:
        top_keyword = "None yet"

    return {
        "user_messages": analytics["user_messages"],
        "bot_replies":   analytics["bot_replies"],
        "top_keyword":   top_keyword,
    }
