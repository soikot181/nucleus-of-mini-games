"""Hangman Game - Guess the word before the hangman is complete"""

import random

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   💀 Hangman Game")
    print("="*30)
    
    # Word categories
    words = {
        'easy': ['cat', 'dog', 'fish', 'bird', 'apple', 'happy', 'smile'],
        'medium': ['python', 'java', 'ruby', 'coding', 'program', 'computer'],
        'hard': ['javascript', 'algorithm', 'database', 'development', 'programming']
    }
    
    # Difficulty selection
    print("\n📊 Choose Difficulty:")
    print("   1. Easy (5-6 letters)")
    print("   2. Medium (6-8 letters)")
    print("   3. Hard (8-12 letters)")
    
    while True:
        diff = input("\n👉 Choose (1/2/3): ")
        if diff == '1':
            word_list = words['easy']
            break
        elif diff == '2':
            word_list = words['medium']
            break
        elif diff == '3':
            word_list = words['hard']
            break
        else:
            print("❌ Invalid choice! Enter 1, 2, or 3")
    
    word = random.choice(word_list).lower()
    guessed_letters = []
    attempts = 6
    
    # Hangman stages
    stages = [
        """
           ------
           |    |
           |    
           |   
           |   
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   
           |   
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |    |
           |   
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|
           |   
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / 
           |
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / \\
           |
        --------
        💀 GAME OVER! 💀
        """
    ]
    
    print(f"\n🎮 Word length: {len(word)} letters")
    print("💡 Tip: Try common letters first (A, E, I, O, U)\n")
    
    while attempts > 0:
        # Display current word state
        display = ''
        for letter in word:
            if letter in guessed_letters:
                display += letter + ' '
            else:
                display += '_ '
        
        print(stages[6 - attempts])
        print(f"\n📝 Word: {display}")
        print(f"💡 Guessed: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"❤️ Attempts left: {attempts}")
        
        guess = input("\n🔤 Guess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!\n")
            continue
        
        if guess in guessed_letters:
            print("❌ You already guessed that letter!\n")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            print("✅ Good guess!\n")
            # Check if won
            if all(letter in guessed_letters for letter in word):
                print(stages[6])
                print(f"\n🎉 CONGRATULATIONS! 🎉")
                print(f"✅ You guessed the word: {word.upper()}")
                print("🏆 You win!")
                return
        else:
            print("❌ Wrong guess!\n")
            attempts -= 1
    
    print(stages[6])
    print(f"\n😔 GAME OVER! The word was: {word.upper()}")
    print("💪 Better luck next time!")