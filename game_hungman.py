import random

# dictionary / word list
words = ["APPLE", "MANGO", "BANANA", "ORANGE", "GRAPES"]

# random word select
word = random.choice(words)


display = ["_"] * len(word)
attempts = 6

stages = [
"""
  O
 /|\\
 / \\
""",
"""
  O
 /|\\
 /
""",
"""
  O
 /|\\
""",
"""
  O
 /|
""",
"""
  O
  |
""",
"""
  O
""",
"""
"""
]

while attempts > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    guess = input("Guess a letter: ").upper()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)
        print(stages[attempts])

# Result
if "_" not in display:
    print("You Win! The word was:", word)
else:
    print("You Lose! The word was:", word)