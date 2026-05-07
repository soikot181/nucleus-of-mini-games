"""Coin Flip Challenge - Bet on coin tosses to win money!"""

import random
import time

def play():
    """Main game function"""
    while True:
        print("\n" + "="*30)
        print("   🪙 Coin Flip Challenge")
        print("="*30)
        
        balance = 100
        print(f"\n💰 Starting balance: ${balance}")
        print("🎲 Rules: Bet on heads or tails")
        print("   • Win = Double your bet!")
        print("   • Lose = Lose your bet!")
        print("\n💡 Commands:")
        print("   • Type 0 - Quit to main menu")
        print("   • Type 'menu' - Return to main menu anytime")
        print("   • Type 'stats' - Show game statistics\n")
        
        wins = 0
        losses = 0
        highest_balance = balance
        rounds_played = 0
        
        while balance > 0:
            print("\n" + "─"*35)
            print(f"💰 Current balance: ${balance}")
            print(f"📊 Win/Loss: {wins}/{losses}")
            if rounds_played > 0:
                win_rate = (wins / rounds_played) * 100
                print(f"📈 Win Rate: {win_rate:.1f}%")
            print("─"*35)
            
            # Get bet
            while True:
                try:
                    bet_input = input("\n💰 Place your bet (or 0 to quit, 'menu' for main menu): $")
                    
                    # Check for quit commands
                    if bet_input.lower() in ['0', 'quit', 'exit', 'q', 'menu']:
                        print(f"\n🎯 Returning to main menu...")
                        print(f"💰 You're leaving with ${balance}!")
                        return  # Exit to main menu
                    
                    bet = int(bet_input)
                    
                    if bet > balance:
                        print(f"❌ You only have ${balance}!")
                        continue
                    if bet <= 0:
                        print("❌ Bet must be positive!")
                        continue
                    break
                except ValueError:
                    print("❌ Enter a valid number or '0' to quit!")
            
            # Choose side
            while True:
                choice = input("\nChoose heads or tails (h/t or 'menu' to quit): ").lower()
                
                # Check for quit
                if choice in ['menu', 'quit', 'exit', 'q']:
                    print(f"\n🎯 Returning to main menu...")
                    print(f"💰 You're leaving with ${balance}!")
                    return
                
                if choice in ['h', 't', 'heads', 'tails']:
                    user_choice = 'heads' if choice in ['h', 'heads'] else 'tails'
                    break
                print("❌ Choose 'h' for heads or 't' for tails! Or type 'menu' to quit")
            
            # Flip coin
            print("\n🪙 Flipping coin...")
            time.sleep(1)
            result = random.choice(['heads', 'tails'])
            print(f"🪙 It's {result.upper()}!")
            
            rounds_played += 1
            
            # Check result
            if user_choice == result:
                print("\n🎉 YOU WIN! 🎉")
                balance += bet
                wins += 1
                print(f"💰 You won ${bet}!")
            else:
                print("\n😔 YOU LOSE!")
                balance -= bet
                losses += 1
                print(f"💸 You lost ${bet}!")
            
            # Update highest balance
            if balance > highest_balance:
                highest_balance = balance
            
            # Performance feedback
            print(f"\n📊 New balance: ${balance}")
            
            # Win streak bonus messages
            if wins >= 3 and wins - losses >= 2:
                print("🔥 HOT STREAK! You're on fire!")
            elif wins >= 5:
                print("🏆 LEGENDARY! Unstoppable winning streak!")
            
            # Balance warnings and celebrations
            if balance >= 300:
                print("🎉 AMAZING! You've tripled your money!")
            elif balance >= 200:
                print("🎁 Great job! You've doubled your money!")
            elif balance < 50 and balance > 0:
                print("⚠️ WARNING: Balance is critically low!")
            
            # Check for major loss
            if losses >= 3 and losses - wins >= 2:
                print("😅 Tough luck! Maybe try a different strategy?")
        
        # Game over when balance reaches 0
        print("\n" + "="*35)
        print("   💀 GAME OVER! 💀")
        print("="*35)
        print(f"💰 Final balance: ${balance}")
        print(f"📊 Final stats - Wins: {wins} | Losses: {losses}")
        if rounds_played > 0:
            win_rate = (wins / rounds_played) * 100
            print(f"📈 Overall Win Rate: {win_rate:.1f}%")
        print(f"🏆 Highest balance achieved: ${highest_balance}")
        print("="*35)
        
        # Performance rating
        if highest_balance >= 300:
            print("\n🏆 INCREDIBLE! You're a coin flip master!")
        elif highest_balance >= 200:
            print("\n👍 GREAT JOB! Very impressive performance!")
        elif wins > losses:
            print("\n🎯 GOOD WORK! You ended with more wins than losses!")
        else:
            print("\n💪 KEEP PRACTICING! Luck will turn around!")
        
        # Ask to play again
        print("\n" + "─"*35)
        play_again = input("Play another round? (yes/no or 'menu' for main menu): ").lower()
        
        if play_again in ['no', 'n', 'quit', 'exit', 'menu', 'q']:
            print("\n👋 Thanks for playing Coin Flip Challenge!")
            print("🎮 Returning to main menu...")
            return  # Exit to main menu
        elif play_again in ['yes', 'y']:
            continue  # Start a new game
        else:
            print("\n❌ Invalid choice! Returning to main menu...")
            return