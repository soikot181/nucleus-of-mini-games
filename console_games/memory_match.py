"""Memory Match Game - Match pairs of cards to test your memory!"""

import random
import time

def play():
    """Main game function"""
    while True:
        print("\n" + "="*30)
        print("   🧠 Memory Match Game")
        print("="*30)
        
        # Game settings
        print("\n📊 Select Difficulty:")
        print("   1. Easy (4x4 grid - 8 pairs)")
        print("   2. Medium (4x4 grid - 8 pairs)")
        print("   3. Hard (4x4 grid - 8 pairs)")
        print("   4. Quit to main menu")
        
        diff_choice = input("\n👉 Choose (1-4): ")
        
        if diff_choice == '4':
            print("\n👋 Returning to main menu...")
            return
        
        # Set timer based on difficulty
        if diff_choice == '1':
            time_limit = None  # No time limit
            print("\n🎮 Easy Mode: No time limit!")
        elif diff_choice == '2':
            time_limit = 120  # 2 minutes
            print("\n🎮 Medium Mode: 2 minute time limit!")
        elif diff_choice == '3':
            time_limit = 60   # 1 minute
            print("\n🎮 Hard Mode: 1 minute time limit!")
        else:
            print("❌ Invalid choice! Starting Easy mode...")
            time_limit = None
        
        # Create card pairs
        emojis = ['🐶', '🐱', '🐭', '🐹', '🐰', '🦊', '🐻', '🐼']
        cards = emojis * 2
        random.shuffle(cards)
        
        revealed = [False] * 16
        matches = 0
        attempts = 0
        
        print("\n🎮 Game Rules:")
        print("   • Match pairs of cards")
        print("   • Enter card numbers (1-16)")
        print("   • Type 'quit' anytime to exit")
        print("   • Fewest attempts wins!")
        print("\n" + "="*30)
        input("Press Enter to start...")
        
        def display_board():
            print("\n" + "─"*35)
            for i in range(0, 16, 4):
                row = ""
                for j in range(4):
                    idx = i + j
                    if revealed[idx]:
                        row += f"  {cards[idx]}  "
                    else:
                        row += f" [{idx+1:2d}] "
                print(row)
            print("─"*35)
        
        start_time = time.time()
        game_quit = False
        
        while matches < 8 and not game_quit:
            # Check time limit
            if time_limit:
                elapsed = time.time() - start_time
                remaining = time_limit - elapsed
                if remaining <= 0:
                    print("\n" + "="*30)
                    print("   ⏰ TIME'S UP!")
                    print("="*30)
                    print(f"   ✅ Matches: {matches}/8")
                    print(f"   🎯 Attempts: {attempts}")
                    print("="*30)
                    print("\n😔 Time limit exceeded! Better luck next time!")
                    break
                
                minutes = int(remaining // 60)
                seconds = int(remaining % 60)
                print(f"\n⏱️ Time remaining: {minutes}:{seconds:02d}")
            
            display_board()
            print(f"\n📊 Matches: {matches}/8 | Attempts: {attempts}")
            print("💡 Type 'quit' to exit to main menu")
            
            # First card selection
            while True:
                first_input = input("\n🔢 First card (1-16): ").strip().lower()
                
                if first_input in ['quit', 'exit', 'q', 'menu']:
                    print("\n👋 Returning to main menu...")
                    game_quit = True
                    break
                
                try:
                    first = int(first_input) - 1
                    if 0 <= first <= 15:
                        if not revealed[first]:
                            break
                        print("❌ Card already revealed!")
                    else:
                        print("❌ Enter 1-16!")
                except ValueError:
                    print("❌ Enter a valid number or 'quit' to exit!")
            
            if game_quit:
                break
            
            revealed[first] = True
            display_board()
            
            # Second card selection
            while True:
                second_input = input("\n🔢 Second card (1-16): ").strip().lower()
                
                if second_input in ['quit', 'exit', 'q', 'menu']:
                    print("\n👋 Returning to main menu...")
                    game_quit = True
                    break
                
                try:
                    second = int(second_input) - 1
                    if 0 <= second <= 15:
                        if second == first:
                            print("❌ Can't choose same card!")
                            continue
                        if not revealed[second]:
                            break
                        print("❌ Card already revealed!")
                    else:
                        print("❌ Enter 1-16!")
                except ValueError:
                    print("❌ Enter a valid number or 'quit' to exit!")
            
            if game_quit:
                # Reset the revealed card before quitting
                revealed[first] = False
                break
            
            revealed[second] = True
            display_board()
            attempts += 1
            
            # Check match
            if cards[first] == cards[second]:
                print(f"\n✅ MATCH! {cards[first]} matches!")
                matches += 1
                
                # Give encouragement
                if matches == 4:
                    print("🎉 Halfway there! Keep going!")
                elif matches == 7:
                    print("🌟 One more pair to go!")
            else:
                print(f"\n❌ NO MATCH! {cards[first]} and {cards[second]} don't match")
                revealed[first] = False
                revealed[second] = False
                
                # Give hint if needed
                if attempts >= 10 and matches < 4:
                    print("💡 Tip: Try to remember the positions of revealed cards!")
            
            time.sleep(0.8)  # Small delay before next turn
        
        # Game completed successfully (not quit)
        if not game_quit and matches == 8:
            end_time = time.time()
            time_taken = round(end_time - start_time, 2)
            
            print("\n" + "="*30)
            print("   🎉 GAME COMPLETE!")
            print("="*30)
            print(f"   ✅ Matches: 8/8")
            print(f"   🎯 Attempts: {attempts}")
            print(f"   ⏱️ Time: {time_taken} seconds")
            print("="*30)
            
            # Performance rating
            if attempts <= 10:
                print("\n🏆 AMAZING! You have a fantastic memory!")
                print("🎯 You're a memory master!")
            elif attempts <= 15:
                print("\n👍 GOOD JOB! Great memory skills!")
                print("💪 A few more tries and you'll be perfect!")
            elif attempts <= 20:
                print("\n📚 NOT BAD! Keep practicing!")
                print("💡 Try to focus on card positions")
            else:
                print("\n💪 KEEP PRACTICING! Memory gets better with practice!")
                print("🎯 Next time, try to remember where each card is!")
            
            # Time bonus
            if time_limit and time_taken < time_limit:
                time_bonus = time_limit - time_taken
                print(f"\n🎁 Time bonus! You finished {int(time_bonus)} seconds early!")
        
        # Show statistics for quit game
        elif game_quit and matches > 0:
            print("\n" + "─"*35)
            print("📊 GAME STATISTICS:")
            print(f"   ✅ Matches completed: {matches}/8")
            print(f"   🎯 Attempts made: {attempts}")
            if matches > 0:
                accuracy = (matches * 2 / attempts * 100) if attempts > 0 else 0
                print(f"   📈 Accuracy: {accuracy:.1f}%")
            print("─"*35)
        
        # Ask to play again
        if not game_quit or matches > 0:
            print("\n" + "─"*35)
            play_again = input("Play again? (yes/no): ").lower()
            
            if play_again in ['no', 'n', 'quit', 'exit', 'q']:
                print("\n👋 Thanks for playing Memory Match!")
                print("🎮 Returning to main menu...")
                return
            elif play_again in ['yes', 'y']:
                continue  # Play again
            else:
                print("\n❌ Invalid choice! Returning to main menu...")
                return
        else:
            return