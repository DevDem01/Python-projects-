import higher_logo as pic
import higher_data as data
import random
import math

DATA = data.info
score = 0
game_on=True
mode=["least","most"]


# generate random number
def generate_index():
    random_index = math.floor(random.random() * len(DATA))
    return random_index


# display the logo and greet the user
def greeting():
    return print(pic.logo)


# ask the user a question
def ask_user_question(mode):
    
    # generate random index for current choice   
    index1 = generate_index()
    index2 = generate_index()
    
    while index1==index2:
          index1 = generate_index()
          index2 = generate_index()  
     
    # first character properties
    choiceA = DATA[index1]["followers"]
    char_name = DATA[index1]["name"]
    char_location = DATA[index1]["location"]

    # Second character properties
    choiceB = DATA[index2]["followers"]
    char2_name = DATA[index2]["name"]
    char2_location = DATA[index2]["location"]
      
    # dipslay choices for the user to select
    print(f"Who has the {mode} followers ")
    print(f"Choice A: {DATA[index1]["name"]}, {char_location}: ")

    print("\n" * 2)

    print(f"Choice B: {DATA[index2]["name"]}, {char2_location}: ")

    user_choice = (input("Make a choice 'A' or 'B': ").strip().lower())
    return user_choice, choiceA, choiceB


# determine who has the most followers
def most_followers(choice, A, B):
    global score
    global game_on
    # check if the users choice has the largest follower count
    if choice == "a" and A > B:
        greeting()
        score += 1
        return print(f"Correct choice score {score}")
        
    if choice == "b" and B > A:
        greeting()
        score += 1
        return print(f"Correct choice score {score}")
    greeting()
    print(f"incorrect choice score {score}")
    game_on=False

#create function that checks who has the lowest followers
def least_followers(choice,A,B):
       global score
       global game_on
        # check if the users choice has the largest follower count
       if choice == "a" and A < B:
            greeting()
            score += 1
            return print(f"Correct choice score {score}")
            
       if choice == "b" and B < A:
            greeting()
            score += 1
            return print(f"Correct choice score {score}")
       greeting()
       print(f"incorrect choice score {score}")
       game_on=False

# create game logic and follow
def play_game():
    global mode
    greeting()
    while game_on:
        choice=random.choice(mode)
        user,a,b=ask_user_question(choice)
        if choice=="least":
           least_followers(user,a,b)
        if choice =="most":
            most_followers(user,a,b) 


def main():
    play_game()



