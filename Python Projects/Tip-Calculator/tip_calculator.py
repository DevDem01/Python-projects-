def eachPerson(amount,tip,people):
    if(tip=="12"):
        temp=int(amount)*.12
    elif(tip=="10"):
        temp=int(amount)*.10
    elif(tip=="15"):
        temp=int(amount)*.15
    each=(int(amount)+temp)/int(people)
    return print(f"Each person should pay {round(each,2)}")
    
    
# print the intro
print("Welcome to the tip calculator")
# ask the user what is the bill
amount=input("Please Enter the bill:$ ").strip()
# ask how much of a tip to leave
tip=input("What percentage tip would you like to leave 10%, 12%, or 15%: ").strip()
# Ask how many to split the bill with
people=input("How many people are splitting the bill: ").strip()
# The display how much each person should display 
eachPerson(amount,tip,people)