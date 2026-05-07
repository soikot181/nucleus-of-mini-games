#!/usr/bin/env python3
"""
Mini Games Hub - Main Entry Point
A collection of 16 fun mini games including console and turtle graphics games
"""

import sys
import os
import time

# Add the current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import console games
from console_games import (
    guessing, hangman, quiz, rps, dice, password_checker,
    word_scrambler, coin_flip, memory_match, mystery_box, two_player_guess
)

# Import turtle games
from turtle_games import racing, drawing, obstacle, race_2p

from utils.helpers import clear_screen, print_header, get_user_choice
from utils.constants import GAME_NAMES, VERSION

class MiniGamesHub:
    """Main application class for Mini Games Hub"""
    
    def __init__(self):
        self.running = True
        self.games = {
            '1': ('🏁 Turtle Racing', racing.play),
            '2': ('🎨 Turtle Drawing', drawing.play),
            '3': ('👥 Two Player Race', race_2p.play),
            '4': ('🚧 Obstacle Avoidance', obstacle.play),
            '5': ('🔢 Number Guessing', guessing.play),
            '6': ('🪨📄✂️ Rock Paper Scissors', rps.play),
            '7': ('🎲 Dice Rolling', dice.play),
            '8': ('🔐 Password Checker', password_checker.play),
            '9': ('📝 Word Scrambler', word_scrambler.play),
            '10': ('👥 Two Player Guessing', two_player_guess.play),
            '11': ('💀 Hangman', hangman.play),
            '12': ('🪙 Coin Flip', coin_flip.play),
            '13': ('🧠 Memory Match', memory_match.play),
            '14': ('📚 Trivia Quiz', quiz.play),
            '15': ('🎁 Mystery Box', mystery_box.play),
        }
    
    def display_menu(self):
        """Display the main menu"""
        clear_screen()
        print_header("🎮 WELCOME TO MINI GAMES HUB 🎮", "="*15)
        
        print("\n🐢 TURTLE GRAPHICS GAMES (Opens graphics window):")
        print("-" * 40)
        print("1️⃣  🏁 Turtle Racing (Betting Game)")
        print("2️⃣  🎨 Turtle Drawing Game")
        print("3️⃣  👥 Two Player Turtle Race")
        print("4️⃣  🚧 Obstacle Avoidance Game")
        
        print("\n📚 TEXT-BASED GAMES (Stay in terminal):")
        print("-" * 40)
        print("5️⃣  🔢 Number Guessing Game")
        print("6️⃣  🪨📄✂️ Rock Paper Scissors")
        print("7️⃣  🎲 Dice Rolling Game")
        print("8️⃣  🔐 Password Strength Checker")
        print("9️⃣  📝 Word Scrambler Game")
        print("1️⃣ 0️⃣ 👥 Two Player Guessing Game")
        print("1️⃣ 1️⃣ 💀 Hangman Game")
        print("1️⃣ 2️⃣ 🪙 Coin Flip Challenge")
        print("1️⃣ 3️⃣ 🧠 Memory Match Game")
        print("1️⃣ 4️⃣ 📚 Trivia Quiz Game")
        print("1️⃣ 5️⃣ 🎁 Mystery Box Game")
        print("1️⃣ 6️⃣ 🚪 Exit")
        print("="*50)
        print(f"\n💡 Mini Games Hub v{VERSION}")
        print("💡 Games 1-4 will open a separate graphics window!")
    
    def run_game(self, choice):
        """Run the selected game"""
        if choice == '16':
            print("\n👋 Thanks for playing! Goodbye!")
            print("🎮 Come back soon for more fun!")
            self.running = False
            return
        
        if choice in self.games:
            game_name, game_func = self.games[choice]
            print(f"\n🎮 Launching {game_name}...")
            time.sleep(1)
            
            try:
                game_func()
            except Exception as e:
                print(f"\n❌ {type(e).__name__}: {e}")
                print("Returning to main menu...")
        else:
            print("\n❌ Invalid choice! Please enter 1-16")
        
        input("\nPress Enter to return to main menu...")
    
    def run(self):
        """Main application loop"""
        while self.running:
            self.display_menu()
            choice = get_user_choice("👉 Choose a game (1-16): ", 1, 16)
            self.run_game(choice)

def main():
    """Main entry point"""
    print("🎮 Loading Mini Games Hub...")
    time.sleep(1)
    
    try:
        app = MiniGamesHub()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for playing! Goodbye!")
    except Exception as e:
        print(f"\n❌ {type(e).__name__}: {e}")
        print("Please make sure all files are properly installed.")

if __name__ == "__main__":
    main()