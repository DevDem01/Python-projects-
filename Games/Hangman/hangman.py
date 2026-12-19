import random
import hangman_art
import hangman_words

# Store the possible words that the player can be asked to guess.


# Randomly select one word from the list for this game.
chosenWord = random.choice(hangman_words.word_list)

# Display the Hangman title logo at the start of the game.
print(hangman_art.logo)

# Keep track of every valid letter that the player has guessed.
guessed = set()

# Count incorrect guesses so the game can end after too many mistakes.
wrong_guesses = 0

# Show the starting Hangman drawing before the first guess.
print(hangman_art.stage[wrong_guesses])

# Continue asking for guesses until the player has used all incorrect guesses.
while wrong_guesses < len(hangman_art.stage) - 1:
    # Convert the player's input to lowercase and remove extra spaces.
    userGuess = input("Guess a letter: ").lower().strip()

    # Reject empty input and input that contains more than one character or
    # characters that are not letters.
    if len(userGuess) != 1 or not userGuess.isalpha():
        print("Enter one letter.")
        continue

    # Prevent the player from counting an already-guessed letter again.
    if userGuess in guessed:
        print("You already guessed that letter.")
        continue

    # Record the valid guess before checking whether it belongs in the word.
    guessed.add(userGuess)
    if userGuess not in chosenWord:
        wrong_guesses += 1

    # Display the drawing that matches the number of wrong guesses.
    print(hangman_art.stage[wrong_guesses])

    # Display each letter that has been guessed and hide the others.
    for letter in chosenWord:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    print()  # Move to a new line after displaying the word.

    # The player wins once every letter in the chosen word has been guessed.
    if all(letter in guessed for letter in chosenWord):
        print("You won!")
        break

# If the loop ends because the drawing is complete, tell the player they lost.
if wrong_guesses == len(hangman_art.stage) - 1 and not all(
    letter in guessed for letter in chosenWord
):
    print(f"You lost! The word was {chosenWord}.")