"""Word Scrambler Game - Unscramble the letters to find the word"""

import random

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   📝 Word Scrambler Game")
    print("="*30)
    
    words = {
        'python': 'A popular programming language',
        'computer': 'An electronic device',
        'keyboard': 'Used for typing',
        'monitor': 'Displays information',
        'mouse': 'Used for pointing',
        'internet': 'Global network of computers',
        'programming': 'Writing code',
        'algorithm': 'Step-by-step problem solving',
        'database': 'Organized data collection',
        'function': 'Reusable block of code'
    }
    
    score = 0
    rounds = 5
    
    print(f"\n🎮 You have {rounds} rounds to unscramble words!")
    print("💡 Use the hints to help you!\n")
    input("Press Enter to start...")
    
    words_list = list(words.items())
    
    for i in range(rounds):
        word, hint = random.choice(words_list)
        scrambled = list(word)
        random.shuffle(scrambled)
        scrambled_word = ''.join(scrambled)
        
        print(f"\n📌 Round {i+1}/{rounds}")
        print(f"💡 Hint: {hint}")
        print(f"🔀 Scrambled: {scrambled_word}")
        
        guess = input("\n👉 Your guess: ").lower()
        
        if guess == word:
            print("✅ CORRECT! +1 point")
            score += 1
        else:
            print(f"❌ WRONG! The word was: {word}")
        
        print(f"📊 Score: {score}/{i+1}")
    
    # Final score
    print("\n" + "="*30)
    print("   🎯 GAME COMPLETE")
    print("="*30)
    print(f"   🏆 Final Score: {score}/{rounds}")
    print(f"   📈 Percentage: {(score/rounds*100):.1f}%")
    print("="*30)
    
    if score == rounds:
        print("\n🏆 PERFECT! You're a word master!")
    elif score >= 3:
        print("\n👍 GOOD JOB! Keep practicing!")
    else:
        print("\n📚 KEEP LEARNING! Try again!")