"""Dice Rolling Game - Roll against the computer"""

import random
import time

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   🎲 Dice Rolling Game")
    print("="*30)
    
    wins = 0
    losses = 0
    ties = 0
    
    print("\n🎮 Rules:")
    print("   • Roll the dice and try to get a higher number than the computer")
    print("   • Higher number wins!")
    print("   • Press Enter to roll\n")
    
    while True:
        # Show score
        total = wins + losses + ties
        print("\n" + "─"*30)
        print(f"📊 Score - Wins: {wins} | Losses: {losses} | Ties: {ties}")
        if total > 0:
            print(f"📈 Win Rate: {(wins/total*100):.1f}%")
        print("─"*30)
        
        input("Press Enter to roll the dice...")
        
        print("\n🎲 Rolling dice...")
        time.sleep(1)
        
        your_roll = random.randint(1, 6)
        computer_roll = random.randint(1, 6)
        
        # Dice display
        dice_faces = {
            1: "⚀", 2: "⚁", 3: "⚂",
            4: "⚃", 5: "⚄", 6: "⚅"
        }
        
        print(f"\n🎲 You rolled: {your_roll} {dice_faces[your_roll]}")
        print(f"💻 Computer rolled: {computer_roll} {dice_faces[computer_roll]}")
        
        if your_roll > computer_roll:
            print("\n🎉 YOU WIN!")
            wins += 1
        elif your_roll < computer_roll:
            print("\n💻 COMPUTER WINS!")
            losses += 1
        else:
            print("\n🤝 IT'S A TIE!")
            ties += 1
        
        # Play again
        again = input("\nPlay again? (yes/no): ").lower()
        if again not in ['yes', 'y']:
            break
    
    print(f"\n🎯 Final Score - Wins: {wins} | Losses: {losses} | Ties: {ties}")
    if wins > losses:
        print("🏆 You're on fire! Great job!")
    elif wins == losses:
        print("🤝 Well played! It was a close game!")
    else:
        print("💪 Keep practicing! Better luck next time!")