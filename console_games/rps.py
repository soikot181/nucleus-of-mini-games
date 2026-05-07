"""Rock Paper Scissors Game - Classic hand game"""

import random

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   🪨📄✂️ Rock Paper Scissors")
    print("="*30)
    
    choices = {
        '1': 'rock',
        '2': 'paper', 
        '3': 'scissors'
    }
    
    emojis = {
        'rock': '🪨',
        'paper': '📄',
        'scissors': '✂️'
    }
    
    wins = 0
    losses = 0
    ties = 0
    
    print("\n📖 Rules:")
    print("   • Rock crushes Scissors")
    print("   • Scissors cuts Paper")
    print("   • Paper covers Rock")
    print("   • Press 'q' to quit anytime\n")
    
    while True:
        # Show score
        total = wins + losses + ties
        win_rate = (wins / total * 100) if total > 0 else 0
        print("\n" + "─"*30)
        print(f"📊 Score - Wins: {wins} | Losses: {losses} | Ties: {ties}")
        print(f"📈 Win Rate: {win_rate:.1f}%")
        print("─"*30)
        
        # Show menu
        print("\n🎮 Choose:")
        print("   1. Rock 🪨")
        print("   2. Paper 📄")
        print("   3. Scissors ✂️")
        print("   q. Quit")
        
        user = input("\n👉 Your choice: ").lower()
        
        if user == 'q':
            print(f"\n🎯 Final Score - Wins: {wins} | Losses: {losses} | Ties: {ties}")
            if wins > losses:
                print("🏆 Congratulations! You're the champion!")
            elif wins == losses:
                print("🤝 Good game! It was a tie overall!")
            else:
                print("💪 Better luck next time!")
            return
        
        if user not in choices:
            print("❌ Invalid choice! Enter 1, 2, 3, or q")
            continue
        
        user_choice = choices[user]
        computer = random.choice(list(choices.values()))
        
        print(f"\n📱 You: {emojis[user_choice]} {user_choice.upper()}")
        print(f"💻 Computer: {emojis[computer]} {computer.upper()}")
        
        # Determine winner
        if user_choice == computer:
            print("\n🤝 TIE!")
            ties += 1
        elif (user_choice == 'rock' and computer == 'scissors') or \
             (user_choice == 'paper' and computer == 'rock') or \
             (user_choice == 'scissors' and computer == 'paper'):
            print("\n🎉 YOU WIN!")
            wins += 1
        else:
            print("\n💻 COMPUTER WINS!")
            losses += 1

if __name__ == "__main__":
    play()