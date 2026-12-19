import Bid_logo

bid_data={
} 
go=True
print(Bid_logo.logo)


def prompt(): 
    user_name=input("Please enter your name: ")
    user_bid_amount=int(input("Please enter a bid amount: $").strip())
    bid_data[user_name]=user_bid_amount

def winner(data):
    highest=0
    name=""
    for key in data:
        if data[key]>highest:
            highest=data[key]
            name=key
    return name

           

while go:
        prompt()
        other_bidder=input("Would someone else like to bid: ").lower().strip()
        if other_bidder=="no":
            winner(bid_data)
            bid_winner=winner(bid_data).upper()
            print(f"The winner is: {bid_winner}")
            go=False
        else:
             print("\n"*20)
             continue



    