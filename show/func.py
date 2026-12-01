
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
