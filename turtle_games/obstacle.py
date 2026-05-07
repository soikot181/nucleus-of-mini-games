"""Turtle Obstacle Avoidance - Dodge falling obstacles!"""

import turtle
import random
import time

def play():
    """Main game function"""
    print("\n" + "="*40)
    print("   🚧 TURTLE OBSTACLE AVOIDANCE")
    print("="*40)
    
    # Setup screen
    screen = turtle.Screen()
    screen.clear()
    screen.bgcolor("skyblue")
    screen.title("Avoid the Obstacles!")
    screen.setup(width=800, height=600)
    screen.tracer(0)  # Turn off animation for smoother gameplay
    
    # Player turtle
    player = turtle.Turtle()
    player.shape("turtle")
    player.color("green")
    player.penup()
    player.goto(0, -250)
    player.setheading(90)
    
    # Score display
    score_turtle = turtle.Turtle()
    score_turtle.hideturtle()
    score_turtle.penup()
    score_turtle.goto(-380, 260)
    score_turtle.write("Score: 0", font=("Arial", 16, "bold"))
    
    score = 0
    obstacles = []
    
    def create_obstacle():
        """Create a new obstacle"""
        obstacle = turtle.Turtle()
        obstacle.shape("square")
        obstacle.color("red")
        obstacle.shapesize(stretch_wid=1, stretch_len=2)
        obstacle.penup()
        x = random.randint(-350, 350)
        y = random.randint(300, 400)
        obstacle.goto(x, y)
        obstacles.append(obstacle)
    
    def move_left():
        x = player.xcor()
        if x > -350:
            player.setx(x - 25)
    
    def move_right():
        x = player.xcor()
        if x < 350:
            player.setx(x + 25)
    
    def update_score():
        score_turtle.clear()
        score_turtle.write(f"Score: {score}", font=("Arial", 16, "bold"))
    
    # Controls
    screen.listen()
    screen.onkey(move_left, "Left")
    screen.onkey(move_right, "Right")
    
    print("\n🎮 GAME INSTRUCTIONS:")
    print("   ⬅️  Left Arrow - Move Left")
    print("   ➡️  Right Arrow - Move Right")
    print("   🚗 Avoid the red obstacles!")
    print("   ✨ Survive as long as possible!")
    print("\n💡 The longer you survive, the higher your score!")
    print("🏁 Starting in 3 seconds...\n")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    print("   GO! 🏁\n")
    
    game_over = False
    frame_count = 0
    speed = 8
    
    # Game loop
    while not game_over:
        frame_count += 1
        
        # Create obstacle every 20-40 frames
        if frame_count % random.randint(20, 40) == 0:
            create_obstacle()
            score += 1
            update_score()
            
            # Increase difficulty with score
            if score % 10 == 0 and speed < 20:
                speed += 1
                print(f"⚠️ Warning! Difficulty increased! Speed: {speed}")
        
        # Move obstacles down
        for obstacle in obstacles[:]:
            y = obstacle.ycor()
            obstacle.sety(y - speed)
            
            # Remove off-screen obstacles
            if y < -300:
                obstacle.hideturtle()
                obstacles.remove(obstacle)
            
            # Check collision
            if player.distance(obstacle) < 25:
                game_over = True
                break
        
        screen.update()
        time.sleep(0.02)
    
    # Game over
    print(f"\n💀 GAME OVER!")
    print(f"🎯 Final Score: {score}")
    print(f"🏆 You survived {score} obstacles!")
    
    # Show game over text
    game_over_text = turtle.Turtle()
    game_over_text.hideturtle()
    game_over_text.penup()
    game_over_text.color("red")
    game_over_text.goto(0, 0)
    game_over_text.write(f"GAME OVER!\nScore: {score}", 
                        align="center", 
                        font=("Arial", 24, "bold"))
    
    time.sleep(3)
    screen.bye()
    turtle.done()