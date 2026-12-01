
def chosse_player():
    choose = input(" ==press == 'd' for change hand  || or 'n' for kepp your hand")
    while choose not in["d" ,"n"]:
        choose = input(" ==press ==   'd' for change hand  || or 'n' for kepp your hand")
    if choose =="n":
        return False
    else:
        return True    
            


def player_turn(player,paket):
    print(player)
    cards = input("choose 1- 3 cards to change")
    cards = cards.split()
    cards = cards[::-1]
    print(cards)
    for card in cards:
        card = int(card)
        player.pop(card-1)
    for i in range(len(cards)):
        player.append(paket.pop())    
    return player    

def computer_flash(computer):
    numbers = [card["num"] for card in computer]
    colors = [card["color"] for card in computer]
    if len(set(colors)) == 1 and len(set(numbers)) == 5:
        return True
    return False 

def computer_turn(computer ,paket):
    dict ={}    
    for i in range(0 , len(computer)):
        number = computer[i]["num"]
        if   number  not in dict:
            dict[number] = []
        dict[number].append(i)
    bad_cards = []
    for key ,val in  dict.items():
        if len(val) < 2:
            bad_cards += val

    if len(bad_cards)==5:
        new_computer =  sorted( computer  ,key=lambda p:(p["val"]))
        new_computer[0] = paket.pop()
        new_computer [1] =paket.pop()
        new_computer [2] = paket.pop()
    else:
        for card in bad_cards:
            card =int(card)
            computer[card]  = paket.pop()
        new_computer =computer    
    return new_computer 








 



    




    





