"""Trivia Quiz Game - Test your knowledge with multiple choice questions"""

import random

def play():
    """Main game function"""
    print("\n" + "="*30)
    print("   📚 Trivia Quiz Game")
    print("="*30)
    
    # Questions database
    questions = [
        {"q": "What is the capital of France?", 
         "opts": ["A. London", "B. Berlin", "C. Paris", "D. Madrid"], 
         "ans": "C"},
        
        {"q": "Which planet is known as the Red Planet?", 
         "opts": ["A. Mars", "B. Jupiter", "C. Venus", "D. Saturn"], 
         "ans": "A"},
        
        {"q": "Who painted the Mona Lisa?", 
         "opts": ["A. Van Gogh", "B. Picasso", "C. Da Vinci", "D. Rembrandt"], 
         "ans": "C"},
        
        {"q": "What is the largest ocean on Earth?", 
         "opts": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"], 
         "ans": "D"},
        
        {"q": "Which year did World War II end?", 
         "opts": ["A. 1943", "B. 1944", "C. 1945", "D. 1946"], 
         "ans": "C"},
        
        {"q": "What is the chemical symbol for Gold?", 
         "opts": ["A. Go", "B. Gd", "C. Au", "D. Ag"], 
         "ans": "C"},
        
        {"q": "Who wrote 'Romeo and Juliet'?", 
         "opts": ["A. Charles Dickens", "B. Jane Austen", "C. William Shakespeare", "D. Mark Twain"], 
         "ans": "C"},
        
        {"q": "What is the fastest land animal?", 
         "opts": ["A. Lion", "B. Cheetah", "C. Leopard", "D. Tiger"], 
         "ans": "B"},
        
        {"q": "Who developed the theory of relativity?", 
         "opts": ["A. Newton", "B. Galileo", "C. Einstein", "D. Tesla"], 
         "ans": "C"},
        
        {"q": "Which is the smallest continent?", 
         "opts": ["A. Europe", "B. Australia", "C. Antarctica", "D. South America"], 
         "ans": "B"}
    ]
    
    random.shuffle(questions)
    score = 0
    total = len(questions)
    
    print(f"\n🎮 Total Questions: {total}")
    print("💡 Answer with A, B, C, or D\n")
    input("Press Enter to start quiz...")
    
    for i, q in enumerate(questions, 1):
        print(f"\n📌 Question {i}/{total}")
        print(f"❓ {q['q']}")
        for opt in q['opts']:
            print(f"   {opt}")
        
        while True:
            answer = input("\n👉 Your answer: ").upper().strip()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print("❌ Invalid! Enter A, B, C, or D")
        
        if answer == q['ans']:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Answer was {q['ans']}")
    
    # Show results
    percentage = (score / total) * 100
    print("\n" + "="*30)
    print("   📊 QUIZ COMPLETE")
    print("="*30)
    print(f"   ✅ Correct: {score}")
    print(f"   ❌ Wrong: {total - score}")
    print(f"   📈 Score: {percentage:.1f}%")
    print("="*30)
    
    if percentage >= 80:
        print("\n🏆 EXCELLENT! You're a trivia master!")
    elif percentage >= 60:
        print("\n👍 GOOD JOB! Keep learning!")
    elif percentage >= 40:
        print("\n📚 NOT BAD! Study more and try again!")
    else:
        print("\n💪 KEEP PRACTICING! You'll do better next time!")
    
    # Play again option
    again = input("\nPlay again? (yes/no): ").lower()
    if again in ['yes', 'y']:
        play()