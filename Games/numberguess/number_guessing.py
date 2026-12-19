import number_guessing_logo as logo
import random


def greetings():
    """welcomes the user to the game """
    print(logo.logo)
    print("Greetings I hope your ready to play")


def difficulty():
    """prompts the user to specify game mode difficulty """
    game_mode = (
        input("Please select level of difficulty 'easy' or 'hard': ").strip().lower()
    )
    return game_mode
def generate_random(num1):
     """generates a random number for the game """
     number = random.randint(0, num1)
     return number

def check_guess(number, attempts):
    """Checks the number the user guessed
    and evaluates the number"""
    while attempts > 0:
        user_guess = int(input("Make a guess "))

        if user_guess == number:
           return print("Congratulations you have won the game.")
           
        elif user_guess > number:
            print("Guess to high try again: ")

        elif user_guess < number:
            print("Guess to low try again: ")
        attempts -= 1
    if user_guess != number:
       return print(f"Sorry maybe next time attempts {attempts}")

def play_game(mode):
    """Begins the game for the user to start playing"""
    if mode == "easy":
        attempts = 9
        number = generate_random(25)
        check_guess(number, attempts)
    elif mode == "hard":
        attempts = 3
        number = generate_random(25)
        check_guess(number, attempts)


