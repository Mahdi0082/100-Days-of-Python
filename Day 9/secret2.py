from logo import logo
print(logo)

print("Welcome to the secret auction")

bidders= {}

def winner(bidders):
    highest = 0
    for x in bidders:
        if bidders[x] > highest:
            highest = bidders[x]

    winners = []
    for x in bidders:
        if bidders[x] == highest:
            winners.append(x)

    if len(winners) == 1:
        print(f"The winner is {winners[0]} with a bid of ${highest}")
    else:
        print(f"It's a tie between {' and '.join(winners)} with a bid of ${highest}")
    
new_bidders = True
while new_bidders:
    name = input("What's your name? ")
    bid = int(input("Enter your bid: "))
    bidders[name]= bid
    
    new = input("Are there any other bidders? Type 'yes' or 'no' ").lower()
    if new == 'yes':
        print("\n " * 100)
    elif new == 'no':
        new_bidders = False
    else:
        print('Wrong input')
    
winner(bidders)
    