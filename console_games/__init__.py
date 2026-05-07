"""
Console-based text games module
All text-based games that run in the terminal
"""

from . import guessing
from . import hangman
from . import quiz
from . import rps
from . import dice
from . import password_checker
from . import word_scrambler
from . import coin_flip
from . import memory_match
from . import mystery_box
from . import two_player_guess

__all__ = [
    'guessing',
    'hangman',
    'quiz',
    'rps',
    'dice',
    'password_checker',
    'word_scrambler',
    'coin_flip',
    'memory_match',
    'mystery_box',
    'two_player_guess'
]