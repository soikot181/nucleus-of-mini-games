"""Two Player Guessing Game - Player 1 sets number, Player 2 guesses!"""

import time

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   👥 Two Player Guessing Game")
    print("="*30)
    print("\n👤 Player 1: Set the secret number")
    print("👤 Player 2: Guess the number")
    print("\n💡 Player 2 gets hints: Higher/Lower\n")
    
    while True:
        # Player 1 sets number
        while True:
            try:
                secret = int(input("\n🔐 Player 1 - Enter secret number (1-100): "))
                if 1 <= secret <= 100:
                    break
                print("❌ Please enter a number between 1 and 100!")
            except ValueError:
                print("❌ Please enter a valid number!")
        
        # Clear screen effect
        print("\n" * 3)
        print("="*30)
        print("   👤 PLAYER 2'S TURN")
        print("="*30)
        
        # Player 2 guesses
        attempts = 0
        start_time = time.time()
        
        print("\n🎯 Guess the number between 1 and 100!\n")
        
        while True:
            try:
                guess = int(input(f"Attempt {attempts+1} - Your guess: "))
                attempts += 1
                
                if guess < secret:
                    print("📈 TOO LOW! Try a higher number\n")
                elif guess > secret:
                    print("📉 TOO HIGH! Try a lower number\n")
                else:
                    end_time = time.time()
                    time_taken = round(end_time - start_time, 2)
                    
                    print("\n" + "="*30)
                    print("   🎉 CORRECT!")
                    print("="*30)
                    print(f"   ✅ Number: {secret}")
                    print(f"   🎯 Attempts: {attempts}")
                    print(f"   ⏱️ Time: {time_taken} seconds")
                    print("="*30)
                    
                    # Rating system
                    if attempts <= 3:
                        print("\n🏆 AMAZING! You're a mind reader!")
                    elif attempts <= 5:
                        print("\n👍 GREAT JOB! Very impressive!")
                    elif attempts <= 7:
                        print("\n🎯 GOOD WORK! Well done!")
                    else:
                        print("\n💪 NICE! Keep practicing to get faster!")
                    break
            except ValueError:
                print("❌ Please enter a valid number!\n")
        
        # Play again?
        again = input("\nPlay again? (yes/no): ").lower()
        if again not in ['yes', 'y']:
            print("\n🎉 Thanks for playing!")
            break
                    