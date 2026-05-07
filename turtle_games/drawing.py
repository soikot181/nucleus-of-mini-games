"""Turtle Drawing Game - Draw anything using your keyboard!"""

import turtle

def play():
    """Main game function"""
    print("\n" + "="*40)
    print("   🎨 TURTLE DRAWING GAME")
    print("="*40)
    
    # Setup screen
    screen = turtle.Screen()
    screen.clear()
    screen.bgcolor("white")
    screen.title("Turtle Drawing - Use Arrow Keys!")
    screen.setup(width=800, height=600)
    
    # Create drawing turtle
    artist = turtle.Turtle()
    artist.shape("turtle")
    artist.speed(3)
    artist.pensize(3)
    artist.color("blue")
    
    print("\n🎮 CONTROL INSTRUCTIONS:")
    print("   ⬆️  Up Arrow - Move Forward")
    print("   ⬇️  Down Arrow - Move Backward")
    print("   ⬅️  Left Arrow - Turn Left")
    print("   ➡️  Right Arrow - Turn Right")
    print("   Space - Lift/Put Pen (Draw/Don't Draw)")
    print("   C - Change Color")
    print("   R - Reset Drawing")
    print("   Q - Quit Drawing Game")
    
    colors = ["red", "blue", "green", "orange", "purple", "pink", "brown", "black", "yellow", "cyan"]
    color_index = 0
    
    def move_forward():
        artist.forward(20)
    
    def move_backward():
        artist.backward(20)
    
    def turn_left():
        artist.left(15)
    
    def turn_right():
        artist.right(15)
    
    def toggle_pen():
        if artist.isdown():
            artist.penup()
            print("✏️ Pen UP (not drawing)")
        else:
            artist.pendown()
            print("✏️ Pen DOWN (drawing)")
    
    def change_color():
        nonlocal color_index
        color_index = (color_index + 1) % len(colors)
        artist.color(colors[color_index])
        print(f"🎨 Color changed to {colors[color_index]}")
    
    def reset_drawing():
        artist.clear()
        artist.penup()
        artist.home()
        artist.pendown()
        artist.color(colors[color_index])
        print("🔄 Drawing reset!")
    
    def quit_drawing():
        print("\n👋 Exiting drawing game...")
        screen.bye()
    
    # Keyboard controls
    screen.listen()
    screen.onkey(move_forward, "Up")
    screen.onkey(move_backward, "Down")
    screen.onkey(turn_left, "Left")
    screen.onkey(turn_right, "Right")
    screen.onkey(toggle_pen, "space")
    screen.onkey(change_color, "c")
    screen.onkey(reset_drawing, "r")
    screen.onkey(quit_drawing, "q")
    
    print("\n✨ Start drawing! Press Q to quit...")
    screen.mainloop()