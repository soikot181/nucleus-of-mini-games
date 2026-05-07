"""Number Guessing Game - Guess the secret number with different difficulty levels"""

import random
import time

def play():
    """Main game function"""
    while True:
        print("\n" + "="*30)
        print("   🔢 Number Guessing Game")
        print("="*30)
        
        # Difficulty selection with quit option
        print("\n📊 Choose Difficulty:")
        print("   1. Easy (1-50, 10 attempts)")
        print("   2. Medium (1-100, 7 attempts)")
        print("   3. Hard (1-200, 5 attempts)")
        print("   4. Quit to Main Menu")
        
        while True:
            diff = input("\n👉 Choose (1/2/3/4): ")
            
            if diff == '4':
                print("\n👋 Returning to main menu...")
                return
            
            if diff == '1':
                max_num = 50
                max_attempts = 10
                break
            elif diff == '2':
                max_num = 100
                max_attempts = 7
                break
            elif diff == '3':
                max_num = 200
                max_attempts = 5
                break
            else:
                print("❌ Invalid choice! Enter 1, 2, 3, or 4")
        
        secret = random.randint(1, max_num)
        attempts = 0
        game_quit = False
        guess = None  # Initialize guess variable
        
        print(f"\n🎯 I'm thinking of a number between 1 and {max_num}")
        print(f"💪 You have {max_attempts} attempts!")
        print("💡 Tip: Use higher/lower hints to narrow it down!")
        print("💡 Type 'quit' anytime to exit to main menu\n")
        
        start_time = time.time()
        
        while attempts < max_attempts and not game_quit:
            try:
                user_input = input(f"Attempt {attempts+1}/{max_attempts} - Your guess: ").strip().lower()
                
                # Check for quit command
                if user_input in ['quit', 'exit', 'q', 'menu']:
                    print("\n👋 Returning to main menu...")
                    game_quit = True
                    break
                
                guess = int(user_input)
                attempts += 1
                
                if guess == secret:
                    end_time = time.time()
                    time_taken = round(end_time - start_time, 2)
                    print(f"\n🎉 CORRECT! 🎉")
                    print(f"✅ The number was {secret}")
                    print(f"📊 You guessed it in {attempts} attempts!")
                    print(f"⏱️ Time taken: {time_taken} seconds")
                    
                    # Performance rating
                    if attempts <= 3:
                        print("🏆 AMAZING! You're a mind reader!")
                        print("🎯 You beat the game with flying colors!")
                    elif attempts <= 5:
                        print("👍 Great job! Very impressive!")
                        print("💪 Almost perfect!")
                    elif attempts <= max_attempts - 2:
                        print("🎯 Good work! Keep practicing!")
                        print("📚 You're getting better!")
                    else:
                        print("🎯 Good work! You did it!")
                        print("💪 Next time try to guess faster!")
                    
                    break
                    
                elif guess < secret:
                    print("📈 HIGHER! Try a bigger number\n")
                else:
                    print("📉 LOWER! Try a smaller number\n")
                    
                remaining = max_attempts - attempts
                print(f"💡 Attempts left: {remaining}")
                
                # Give hints when attempts are running low
                if remaining == 2:
                    print("⚠️ WARNING: Only 2 attempts left!")
                    # Give a bigger hint
                    if secret % 2 == 0:
                        print("💡 HINT: The number is even")
                    else:
                        print("💡 HINT: The number is odd")
                elif remaining == 1:
                    print("⚠️ LAST CHANCE! Make it count!")
                    # Give range hint
                    range_start = max(1, secret - 10)
                    range_end = min(max_num, secret + 10)
                    print(f"💡 HINT: The number is between {range_start} and {range_end}")
                
            except ValueError:
                if user_input not in ['quit', 'exit', 'q', 'menu']:
                    print("❌ Please enter a valid number! (or type 'quit' to exit)\n")
        
        # Show game statistics if not quit early
        if not game_quit:
            print("\n" + "─"*35)
            print("📊 GAME STATISTICS")
            print("─"*35)
            print(f"   🎯 Target Number: {secret}")
            print(f"   🎲 Range: 1-{max_num}")
            print(f"   🔢 Attempts Used: {attempts}/{max_attempts}")
            
            # Check if the user won
            if guess == secret:
                print(f"   🏆 Result: WIN! 🎉")
                print(f"   📈 Success Rate: 100%")
                # Calculate efficiency (how many attempts saved)
                saved_attempts = max_attempts - attempts
                if saved_attempts > 0:
                    print(f"   💪 Saved {saved_attempts} attempt{'s' if saved_attempts > 1 else ''}!")
                # Calculate efficiency percentage
                efficiency = (1 - (attempts / max_attempts)) * 100
                print(f"   ⚡ Efficiency: {efficiency:.0f}%")
                
            elif attempts >= max_attempts:
                print(f"   😔 Result: LOSS 💀")
                if guess is not None:
                    print(f"   📊 Final Guess: {guess}")
                    # Show how close they were
                    difference = abs(guess - secret)
                    if difference <= 5:
                        print(f"   🎯 So close! Only {difference} away!")
                    elif difference <= 20:
                        print(f"   📍 Not bad! {difference} away")
                    else:
                        print(f"   📍 You were {difference} away")
                else:
                    print("   📊 No valid guess made")
            else:
                print(f"   🚪 Result: INCOMPLETE")
                print(f"   📊 Progress: {attempts} attempts made")
                if guess is not None:
                    print(f"   📊 Last Guess: {guess}")
            
            # Calculate and show time taken
            if 'start_time' in locals() and not game_quit:
                end_time = time.time()
                time_taken = round(end_time - start_time, 2)
                print(f"   ⏱️ Time Played: {time_taken} seconds")
            
            print("─"*35)
        
        # Ask to play again (only if not quit from difficulty menu)
        if not game_quit or (game_quit and attempts > 0):
            print("\n" + "─"*35)
            play_again = input("Play again? (yes/no): ").lower()
            
            if play_again in ['no', 'n', 'quit', 'exit', 'q']:
                print("\n👋 Thanks for playing Number Guessing Game!")
                print("🎮 Returning to main menu...")
                return
            elif play_again in ['yes', 'y']:
                continue  # Play again with new game
            else:
                print("\n❌ Invalid choice! Returning to main menu...")
                return
        else:
            return
