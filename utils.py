# utils.py
# ☁️ Utility functions that make ZenPal calm and friendly

import time
import os
import sys

def slow_print(text, delay=0.04):
    """
    Prints text slowly, like it's being typed with care
    Creates a soothing reading experience
    """
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()  # for newline

def clear_screen():
    """
    Clears the screen to create a fresh, uncluttered vibe
    Works across platforms: Mac, Windows, Linux
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def safe_input(prompt):
    """
    Handles unexpected interruptions gently (like Ctrl+C)
    Ensures the program doesn't crash and exits smoothly
    """
    try:
        return input(prompt)
    except (KeyboardInterrupt, EOFError):
        slow_print("\n🙏 No worries. Take your time. We’ll pause here.\n")
        sys.exit(0)
