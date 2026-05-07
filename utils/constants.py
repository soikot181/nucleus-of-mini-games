"""Game constants and configuration"""

VERSION = "1.0.0"

GAME_NAMES = {
    1: "Turtle Racing",
    2: "Turtle Drawing", 
    3: "Two Player Race",
    4: "Obstacle Avoidance",
    5: "Number Guessing",
    6: "Rock Paper Scissors",
    7: "Dice Rolling",
    8: "Password Checker",
    9: "Word Scrambler",
    10: "Two Player Guessing",
    11: "Hangman",
    12: "Coin Flip",
    13: "Memory Match",
    14: "Trivia Quiz",
    15: "Mystery Box"
}

COLORS = {
    "RED": "\033[91m",
    "GREEN": "\033[92m",
    "YELLOW": "\033[93m",
    "BLUE": "\033[94m",
    "PURPLE": "\033[95m",
    "CYAN": "\033[96m",
    "RESET": "\033[0m"
}

DIFFICULTY_SETTINGS = {
    "easy": {"max_num": 50, "attempts": 10},
    "medium": {"max_num": 100, "attempts": 7},
    "hard": {"max_num": 200, "attempts": 5}
}