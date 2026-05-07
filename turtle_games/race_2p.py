"""Two Player Turtle Race - Race against a friend!"""

import turtle
import time

def play():
    """Main game function"""
    print("\n" + "="*40)
    print("   👥 TWO PLAYER TURTLE RACE")
    print("="*40)
    
    # Setup screen
    screen = turtle.Screen()
    screen.clear()
    screen.bgcolor("darkgreen")
    screen.title("Two Player Turtle Race!")
    screen.setup(width=800, height=600)
    
    # Create players
    player1 = turtle.Turtle()
    player1.shape("turtle")
    player1.color("red")
    player1.penup()
    player1.goto(-300, 50)
    
    player2 = turtle.Turtle()
    player2.shape("turtle")
    player2.color("blue")
    player2.penup()
    player2.goto(-300, -50)
    
    # Draw track
    track = turtle.Turtle()
    track.penup()
    track.goto(-350, 100)
    track.pendown()
    track.color("white")
    track.pensize(2)
    track.goto(-350, -100)
    track.penup()
    track.goto(250, 100)
    track.pendown()
    track.goto(250, -100)
    
    # Finish line
    finish = turtle.Turtle()
    finish.penup()
    finish.goto(250, 120)
    finish.color("yellow")
    finish.write("FINISH", font=("Arial", 16, "bold"))
    
    # Instructions
    print("\n🎮 PLAYER CONTROLS:")
    print("   👤 PLAYER 1 (RED TURTLE): Press 'A' to move!")
    print("   👤 PLAYER 2 (BLUE TURTLE): Press 'L' to move!")
    print("\n🏁 First to reach the finish line wins!")
    print("💡 Press keys repeatedly to move your turtle!\n")
    
    game_active = True
    winner = None
    
    def move_p1():
        nonlocal game_active, winner
        if game_active:
            player1.forward(20)
            if player1.xcor() >= 250:
                game_active = False
                winner = "PLAYER 1 (RED)"
                print(f"\n🏆 {winner} WINS! 🏆")
                time.sleep(2)
                screen.bye()
    
    def move_p2():
        nonlocal game_active, winner
        if game_active:
            player2.forward(20)
            if player2.xcor() >= 250:
                game_active = False
                winner = "PLAYER 2 (BLUE)"
                print(f"\n🏆 {winner} WINS! 🏆")
                time.sleep(2)
                screen.bye()
    
    screen.listen()
    screen.onkey(move_p1, "a")
    screen.onkey(move_p2, "l")
    
    print("✨ Press 'A' and 'L' to race!")
    print("🚪 Close the window to exit...")
    
    screen.mainloop()