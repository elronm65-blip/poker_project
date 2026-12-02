
def show_start(round):
    print(f"poker game round : {round}")


def show_player_hand(player):
    print("player hand:")
    i =1
    for card in player:
        print(f'[{i}] {card["num"]}{card["color"]}' , end = " ")
        i += 1
    print()    

def show_new_hand(player):
    print("new player hand:")
    i =1
    for card in player:
        print(f'[{i}] {card["num"]}{card["color"]}' , end = " ")
        i += 1
    print() 

def show_computer_hand(computer):
    print("computer hand:")
    i =1
    for card in computer:
        print(f'[{i}] {card["num"]}{card["color"]}' , end = " ")
        i += 1
    print()    


def show_round(player ,computer , winner ,round ,points_player , points_computer):
    print(f"round:{round}")
    show_player_hand(player)
    show_computer_hand(computer)
    print(f'winner {winner}')
    print(f'points player : {points_player}')
    print(f'points computer : {points_computer}')