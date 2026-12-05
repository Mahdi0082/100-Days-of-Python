import random
from logo import logo

cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]

def check_ace(hand):
    if sum(hand) > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)

def player():
    p_cards = random.choices(cards, k=2)
    check_ace(p_cards)
    print(f'Your Cards are{p_cards}.')
    C_cards = [random.choice(cards)]
    print(f"Computer's first card {C_cards}")
    add = input("Do you want to Hit or Stand? Type 'h' to Hit, 's' to Stand: ").lower()
    while add not in ['h', 's']:
        print("Wrong input. Please type 'h' or 's'.")
        add = input("Do you want to Hit or Stand? Type 'h' to Hit, 's' to Stand: ").lower()

    while add == 'h':
        new = random.choice(cards)
        p_cards.append(new)
        check_ace(p_cards)
        print(f'Your Cards are{p_cards}.')
        if sum(p_cards)>21:
            print("Bust")
            break
        elif sum(p_cards)== 21:
            break
        add = input("Do you want to Hit or Stand? Type 'h' to Hit, 's' to Stand: ").lower()
        while add not in ['h', 's']:
            print("Wrong input. Please type 'h' or 's'.")
            add = input("Do you want to Hit or Stand? Type 'h' to Hit, 's' to Stand: ").lower()

        
    if sum(p_cards) <= 21:
        New_C = random.choice(cards)
        C_cards.append(New_C)
        check_ace(C_cards)
        while sum(C_cards)<17:
            New_C = random.choice(cards)
            C_cards.append(New_C)
            check_ace(C_cards)
    print(f"Computer's cards {C_cards}")
    
    if sum(p_cards)>21:
        print("Bust! Dealer Wins")
    elif sum(C_cards)>21:
            print("You Win")
    elif sum(p_cards)> sum(C_cards):
        print("You Win")
    elif sum(p_cards)==sum(C_cards):
        print("Draw")
    else:
        print("Dealer Wins")
    
    
    
    


game = True

while game:
    X= input("Do you want to play Blackjack? Type 'y' for yes and 'n' for no: ").lower()
    while X not in ['y', 'n']:
        print("Wrong input. Please type 'y' or 'n'.")
        X = input("Do you want to play Blackjack? Type 'y' for yes and 'n' for no: ").lower()

    if X == 'y':
        print(logo)
        player()
    else:
        game = False
