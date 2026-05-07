"""Turtle Racing Betting Game - Bet on your favorite turtle!"""

import turtle
import random
import time

def play():
    """Main game function"""
    print("\n" + "="*40)
    print("   🐢 TURTLE RACING GAME 🏁")
    print("="*40)
    
    # Setup screen
    screen = turtle.Screen()
    screen.clear()
    screen.bgcolor("lightgreen")
    screen.title("Turtle Racing - Place Your Bets!")
    screen.setup(width=800, height=600)
    
    # Draw finish line
    finish_line = turtle.Turtle()
    finish_line.speed(0)
    finish_line.penup()
    finish_line.goto(250, 200)
    finish_line.pendown()
    finish_line.color("red")
    finish_line.pensize(3)
    finish_line.goto(250, -150)
    finish_line.write("FINISH", font=("Arial", 12, "bold"))
    
    # Create turtles
    colors = ["red", "blue", "green", "orange", "purple"]
    turtle_names = ["Flame", "Aqua", "Leaf", "Sunny", "Royal"]
    turtles = []
    y_positions = [100, 50, 0, -50, -100]
    
    print("\n🐢 Meet the racers:")
    for i in range(5):
        racer = turtle.Turtle()
        racer.shape("turtle")
        racer.color(colors[i])
        racer.penup()
        racer.goto(-300, y_positions[i])
        turtles.append(racer)
        print(f"   {i+1}. {turtle_names[i]} ({colors[i].upper()} Turtle)")
    
    # Betting
    print(f"\n💰 You have $100 to bet!")
    balance = 100
    
    while True:
        try:
            bet = int(input(f"\nHow much do you want to bet? (You have ${balance}): $"))
            if bet > balance:
                print(f"❌ You only have ${balance}!")
                continue
            if bet <= 0:
                print("❌ Bet must be positive!")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid number!")
    
    # Choose turtle
    print("\n🎯 Which turtle will win?")
    for i in range(5):
        print(f"   {i+1}. {turtle_names[i]} ({colors[i].upper()})")
    
    while True:
        try:
            choice = int(input("Enter your choice (1-5): "))
            if 1 <= choice <= 5:
                chosen_turtle = colors[choice-1]
                chosen_name = turtle_names[choice-1]
                break
            else:
                print("❌ Please choose 1-5!")
        except ValueError:
            print("❌ Please enter a valid number!")
    
    print(f"\n🎲 You bet ${bet} on {chosen_name} Turtle!")
    print("🏁 RACE STARTING...\n")
    time.sleep(1)
    
    # Race!
    racing = True
    while racing:
        for racer in turtles:
            speed = random.randint(1, 10)
            racer.forward(speed)
            
            if racer.xcor() >= 250:
                winning_color = racer.color()[0]
                # Find winner name
                winner_name = turtle_names[colors.index(winning_color)]
                print(f"\n🏆 The {winner_name} ({winning_color.upper()}) Turtle wins!")
                
                if winning_color == chosen_turtle:
                    winnings = bet * 2
                    balance += winnings
                    print(f"🎉 Congratulations! You won ${winnings}!")
                    print(f"💰 New balance: ${balance}")
                else:
                    balance -= bet
                    print(f"😔 Sorry! You lost ${bet}!")
                    print(f"💰 New balance: ${balance}")
                
                racing = False
                break
        
        time.sleep(0.1)
    
    time.sleep(2)
    screen.bye()
    
    # Play again
    play_again = input("\nPlay again? (yes/no): ").lower()
    if play_again in ['yes', 'y']:
        play()
    else:
        print("\nThanks for racing! 🐢")
        
    screen.mainloop()