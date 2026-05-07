"""Helper utility functions"""

import os

def clear_screen():
    """Clear the terminal screen"""
    print('\n' * 100)

def print_header(text, border_char="=", width=4):
    """Print a formatted header"""
    print("\n" + border_char * width)
    print(f"   {text}")
    print(border_char * width)

def get_number_input(prompt, min_val=None, max_val=None):
    """Get validated numeric input"""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"❌ Value must be at least {min_val}!")
                continue
            if max_val is not None and value > max_val:
                print(f"❌ Value must be at most {max_val}!")
                continue
            return value
        except ValueError:
            print("❌ Please enter a valid number!")

def get_user_choice(prompt, min_choice, max_choice):
    """Get validated menu choice"""
    while True:
        choice = input(prompt).strip()
        if choice.isdigit():
            choice_num = int(choice)
            if min_choice <= choice_num <= max_choice:
                return str(choice_num)
        print(f"❌ Please enter a number between {min_choice} and {max_choice}!")

def print_progress_bar(iteration, total, prefix='', suffix='', length=50, fill='█'):
    """Print a progress bar"""
    percent = "{0:.1f}".format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    bar = fill * filled_length + '-' * (length - filled_length)
    print(f'\r{prefix} |{bar}| {percent}% {suffix}', end='')
    if iteration == total:
        print()