import random
import game_methods

# Let the user know to make a choice 0=rock, 1=scissors,and 2=paper

userChoice =int(input("Please make a choice 0=rock, 1=scissors, and 2=paper: "))
computerChoice = random.randint(0, 2)


def main():
    game_methods.choiceUser(userChoice)
    game_methods.choiceComputer(computerChoice)
    game_methods.winner(userChoice, computerChoice)


if __name__ == "__main__":
    main()
