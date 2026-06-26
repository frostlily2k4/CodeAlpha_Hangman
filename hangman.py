import random

# Hangman drawings
HANGMAN_PICS = [
'''
  +---+
  |   |
      |
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
''',
'''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
'''
]

# List of words
words = ["python", "computer", "program", "developer", "internship"]

def play_game():
    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("\n" + "=" * 40)
    print("🎮        HANGMAN GAME")
    print("=" * 40)
    print("Guess the hidden word one letter at a time.")
    print("Maximum Wrong Guesses:", max_wrong_guesses)
    print("=" * 40)

    while wrong_guesses < max_wrong_guesses:

        print(HANGMAN_PICS[wrong_guesses])

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Guessed Letters:", " ".join(guessed_letters))
        print("Remaining Chances:", max_wrong_guesses - wrong_guesses)

        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", secret_word)
            return

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("✅ Correct Guess!")
        else:
            wrong_guesses += 1
            print("❌ Wrong Guess!")

    print(HANGMAN_PICS[wrong_guesses])
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)


while True:
    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\n👋 Thanks for playing Hangman!")
        break