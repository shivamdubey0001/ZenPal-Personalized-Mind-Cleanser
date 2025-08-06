# main.py
# ❤️ Welcome to ZenPal – your offline emotional support buddy in Python form

from emotion_engine import get_emotions
from suggestions import SUGGESTIONS
from utils import slow_print, clear_screen

def get_user_mood():
    """Get how the user is feeling in plain words"""
    slow_print("🌿 ZenPal: Hey! How are you feeling today?")
    mood_input = input("🧠 Your words: ")
    return mood_input.lower()

def show_suggestions(emotions):
    """Show helpful suggestions based on detected emotions"""
    slow_print("\n✨ Here's something just for you...\n")
    for emotion in emotions:
        suggestion = SUGGESTIONS.get(emotion)
        if suggestion:
            print(f"🧠 Emotion detected: {emotion.capitalize()}")
            print(f"🎧 Music: {suggestion['music']}")
            print(f"📝 Journal Prompt: {suggestion['journal']}")
            print(f"📴 Calming Activity: {suggestion['activity']}")
            print(f"📕 Motivational Quote: {suggestion['quote']}\n")
        else:
            print(f"🤔 No suggestion available for: {emotion}\n")

def start_zenpal():
    """Main flow of the program"""
    clear_screen()
    mood_input = get_user_mood()
    emotions = get_emotions(mood_input)

    if not emotions:
        slow_print("\n😕 Sorry, I couldn't quite feel what you're feeling.")
        slow_print("💡 Try using simple words like 'tired', 'anxious', or 'lost'.\n")
    else:
        show_suggestions(emotions)

if __name__ == "__main__":
    start_zenpal()
