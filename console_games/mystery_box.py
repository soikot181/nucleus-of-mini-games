"""Mystery Box Game - Test your luck with mystery boxes!"""

import random
import time

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   🎁 Mystery Box Game")
    print("="*30)
    
    prizes = {
        '💰 $100 Cash': 100,
        '💎 Diamond': 500,
        '🎁 Jackpot!': 1000,
        '🍕 Pizza': 30,
        '🎫 Lottery Ticket': 10,
        '🐭 Dead Mouse': -20,
        '💻 Broken Computer': -200,
        '💩 Garbage': -50,
        '💣 Explosive': -100,
        '🏆 Trophy': 50
    }
    
    balance = 500
    box_cost = 50
    boxes_opened = 0
    
    print(f"\n💰 Starting balance: ${balance}")
    print(f"🎲 Each mystery box costs ${box_cost}")
    print("🌟 You never know what you'll get!\n")
    
    wins = 0
    losses = 0
    
    while balance >= box_cost:
        print("\n" + "─"*30)
        print(f"💰 Balance: ${balance}")
        print(f"📦 Boxes opened: {boxes_opened}")
        print(f"📊 Wins: {wins} | Losses: {losses}")
        print("─"*30)
        
        input("Press Enter to open a mystery box...")
        
        # Open box
        print("\n🎁 Opening mystery box...")
        time.sleep(1)
        
        prize, value = random.choice(list(prizes.items()))
        balance -= box_cost
        balance += value
        boxes_opened += 1
        
        if value > 0:
            print(f"✨ You found: {prize} +${value}")
            wins += 1
        else:
            print(f"💔 You found: {prize} ${value}")
            losses += 1
        
        print(f"💰 New balance: ${balance}")
        
        # Special messages
        if value >= 500:
            print("\n🎉 JACKPOT! Amazing luck!")
        elif value <= -100:
            print("\n😱 Ouch! That's unfortunate!")
        
        if balance >= 1000:
            print("\n🏆 Congratulations! You reached $1000!")
            break
        elif balance < 100:
            print("\n⚠️ Warning: Balance is getting very low!")
    
    print("\n" + "="*30)
    print("   🎯 GAME OVER")
    print("="*30)
    print(f"   📦 Boxes opened: {boxes_opened}")
    print(f"   💰 Final balance: ${balance}")
    print(f"   📊 Wins: {wins} | Losses: {losses}")
    print("="*30)
    
    if balance > 500:
        print("\n🎉 CONGRATULATIONS! You made a profit!")
    elif balance == 500:
        print("\n🤝 You broke even! Not bad!")
    else:
        print("\n😔 Better luck next time! The boxes can be tricky!")