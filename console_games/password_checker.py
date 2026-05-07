"""Password Strength Checker - Test how strong your passwords are"""

import re

def play():
    """Main game function"""
    while True:
        print("\n" + "="*30)
        print("   🔐 Password Strength Checker")
        print("="*30)
        
        print("\n📋 Password Requirements:")
        print("   ✓ At least 8 characters long")
        print("   ✓ Contains uppercase letters (A-Z)")
        print("   ✓ Contains lowercase letters (a-z)")
        print("   ✓ Contains numbers (0-9)")
        print("   ✓ Contains special characters (!@#$%^&*)")
        print("\n💡 Commands:")
        print("   • Type 'quit' or 'exit' - Return to main menu")
        print("   • Type 'help' - Show requirements again")
        print("   • Type 'test' - Run sample password test\n")
        
        while True:
            password = input("🔑 Enter password to check: ").strip()
            
            # Exit conditions
            if password.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Returning to main menu...")
                return  # This exits back to main menu
            
            # Help command
            if password.lower() == 'help':
                print("\n📋 Password Requirements:")
                print("   ✓ At least 8 characters long")
                print("   ✓ Contains uppercase letters (A-Z)")
                print("   ✓ Contains lowercase letters (a-z)")
                print("   ✓ Contains numbers (0-9)")
                print("   ✓ Contains special characters (!@#$%^&*)")
                continue
            
            # Test command - shows example passwords
            if password.lower() == 'test':
                print("\n📚 SAMPLE PASSWORD TESTS:")
                print("-" * 35)
                test_passwords = [
                    "weak",
                    "WeakPass",
                    "WeakPass123",
                    "Strong@Pass123",
                    "Very$trongP@ssw0rd2024!"
                ]
                for test_pw in test_passwords:
                    test_strength = calculate_strength(test_pw)
                    print(f"   {test_pw:20} → {test_strength}")
                print("-" * 35)
                continue
            
            # If password is empty
            if not password:
                print("❌ Please enter a password!\n")
                continue
            
            # Check strength
            result = check_password_strength(password)
            
            # Ask if user wants to test another password
            print("\n" + "-"*35)
            another = input("Test another password? (yes/no): ").lower()
            if another not in ['yes', 'y']:
                break
        
        # Ask if user wants to return to main menu or continue
        print("\n" + "="*35)
        menu_choice = input("Return to main menu? (yes/no): ").lower()
        if menu_choice in ['yes', 'y']:
            print("\n👋 Returning to main menu...")
            return
        else:
            continue  # Continue with another session

def calculate_strength(password):
    """Calculate password strength and return rating"""
    criteria = {
        'length': len(password) >= 8,
        'uppercase': bool(re.search(r'[A-Z]', password)),
        'lowercase': bool(re.search(r'[a-z]', password)),
        'numbers': bool(re.search(r'\d', password)),
        'special': bool(re.search(r'[!@#$%^&*]', password))
    }
    
    strength = sum(criteria.values())
    
    if strength == 5:
        return "VERY STRONG 🔒"
    elif strength >= 4:
        return "STRONG ✅"
    elif strength >= 3:
        return "MEDIUM ⚠️"
    elif strength >= 2:
        return "WEAK ❌"
    else:
        return "VERY WEAK 💀"

def check_password_strength(password):
    """Check password strength and provide detailed feedback"""
    # Check strength criteria
    criteria = {
        'length': len(password) >= 8,
        'uppercase': bool(re.search(r'[A-Z]', password)),
        'lowercase': bool(re.search(r'[a-z]', password)),
        'numbers': bool(re.search(r'\d', password)),
        'special': bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>/?`~]', password))
    }
    
    strength = sum(criteria.values())
    percentage = (strength / 5) * 100
    
    # Show results
    print("\n" + "─"*35)
    print("📊 STRENGTH ANALYSIS")
    print("─"*35)
    
    # Detailed criteria check
    print("\n📋 Criteria Check:")
    for check, passed in criteria.items():
        status = "✅" if passed else "❌"
        check_name = check.upper()
        if check == 'length':
            check_name = "LENGTH (8+ chars)"
        elif check == 'uppercase':
            check_name = "UPPERCASE (A-Z)"
        elif check == 'lowercase':
            check_name = "LOWERCASE (a-z)"
        elif check == 'numbers':
            check_name = "NUMBERS (0-9)"
        elif check == 'special':
            check_name = "SPECIAL (!@#$%^&*)"
        
        print(f"   {status} {check_name}: {'✓' if passed else '✗'}")
    
    print("─"*35)
    print(f"   📈 Overall Strength: {percentage:.0f}%")
    print(f"   🎯 Score: {strength}/5")
    print("─"*35)
    
    # Security tips and feedback
    print("\n💡 SECURITY TIPS:")
    
    if strength == 5:
        print("   ✅ EXCELLENT! Very strong password! 🌟🌟🌟🌟🌟")
        print("   💪 This password is extremely secure!")
        print("   🎉 Great job creating a strong password!")
        
    elif strength >= 4:
        print("   👍 GOOD! Strong password! 🌟🌟🌟🌟")
        if not criteria['length']:
            print("   ⚠️ Add 2-3 more characters to make it stronger")
        if not criteria['special']:
            print("   ⚠️ Add a special character (!@#$%^&*)")
        print("   💡 Your password is good, but small improvements help!")
        
    elif strength >= 3:
        print("   ⚠️ MEDIUM STRENGTH! Needs improvement! 🌟🌟🌟")
        if not criteria['length']:
            print("   → Make it at least 8 characters long")
        if not criteria['uppercase']:
            print("   → Add uppercase letters (A-Z)")
        if not criteria['special']:
            print("   → Add special characters (!@#$%^&*)")
        print("   💡 Combine uppercase, lowercase, numbers, and symbols!")
        
    elif strength >= 2:
        print("   ❌ WEAK! Not secure enough! 🌟🌟")
        print("   → Use a mix of uppercase and lowercase letters")
        print("   → Add numbers (0-9)")
        print("   → Add special characters (!@#$%^&*)")
        print("   → Make it at least 10-12 characters long")
        print("   💡 Example: MySecure@Pass123")
        
    else:
        print("   💀 VERY WEAK! Extremely easy to hack! 🌟")
        print("   → Minimum 8 characters (12+ is better)")
        print("   → Use uppercase AND lowercase letters")
        print("   → Include numbers AND special characters")
        print("   → Don't use common words like 'password'")
        print("   → Don't use sequential numbers like '123456'")
        print("   💡 Example: C0mpl3x!P@ssw0rd#2024")
    
    # Additional warnings for common weak patterns
    common_weak = ['password', '123456', 'qwerty', 'admin', 'letmein']
    for weak in common_weak:
        if weak in password.lower():
            print("\n   ⚠️ WARNING: Common password detected!")
            print("   → Avoid using common passwords like 'password' or '123456'")
            break
    
    # Length recommendation
    if len(password) < 8:
        print("\n   ⚠️ LENGTH WARNING: Password is too short!")
        print("   → Minimum 8 characters recommended (12+ is better)")
    elif len(password) >= 12 and strength >= 4:
        print("\n   🏆 EXCELLENT! Long and complex password!")
        print("   → Your password is very secure!")
    
    # Check for repeating characters
    if re.search(r'(.)\1{2,}', password):
        print("\n   ⚠️ TIP: Avoid repeating characters (aaa, 111, etc.)")
    
    print("\n" + "="*35)

# Run directly for testing
if __name__ == "__main__":
    play()