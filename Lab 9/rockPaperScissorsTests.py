# Clara Jacobs            11/20/2025

# Making tests for a rock paper scissors game

from rockPaperScissors import determineWinner
from rockPaperScissors import playRound

def test_Winner():
    assert determineWinner("scissors", "rock") == "rock"
    assert determineWinner("paper", "rock") == "paper"
    assert determineWinner("paper", "scissors") == "scissors"
    assert determineWinner("paper", "paper") == "draw"

# Everything else is random......how do I test that.....