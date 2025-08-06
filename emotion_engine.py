# emotion_engine.py
# 💡 This file analyzes your feelings, finds emotion keywords, and maps them to support suggestions

import json
import os

# Optional: Load custom emotion keywords from JSON file if it exists
def load_emotion_map():
    """Load emotion keyword mapping from assets/emotion_map.json"""
    path = os.path.join("assets", "emotion_map.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}

def get_emotions(user_input):
    """
    Breaks user input into words and matches them with known emotional states
    Returns a list of detected emotions
    """
    default_keywords = {
        "anxious": ["worried", "anxious", "nervous", "shaky"],
        "tired": ["exhausted", "fatigued", "tired", "drained"],
        "useless": ["hopeless", "useless", "worthless", "invisible"],
        "lost": ["lost", "confused", "directionless", "empty"],
        "angry": ["angry", "furious", "irritated", "annoyed"],
        "sad": ["sad", "down", "crying", "depressed"]
    }

    custom_map = load_emotion_map()
    combined_map = {**default_keywords, **custom_map}  # combine both

    detected = []
    words = user_input.lower().split()

    # Check each word against emotion lists
    for emotion, keywords in combined_map.items():
        for keyword in keywords:
            if keyword in words and emotion not in detected:
                detected.append(emotion)

    return detected
