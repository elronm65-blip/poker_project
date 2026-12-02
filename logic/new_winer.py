
def taple_hand(player):
    dic ={}
    for p in player:
        if p["val"] not in dic:
            dic[p["val"]] = 0
        dic[p["val"]] += 1
    colors = [p["color"] for p in player]
    colors = set(colors)
    seriot = [val for key, val in dic.items()]
    seriot = sorted(seriot, reverse= True)
    keys = [key for key,vali in dic.items()]
    sorted_list = sorted(keys,key=lambda k: (dic[k],k),reverse=True)
    print(seriot)
    points = 0
    if seriot ==[4,1]:
        points = 7
    if seriot ==[3,2]:
        points =6
    if seriot == [1,1,1,1,1] and len(colors) == 1:
        points =5
    if seriot == [3,1,1]:
        points = 4  
    if seriot == [2 ,2,1]:
        points =3
    if seriot ==[2,1,1,1]:
        points = 2
    if seriot == [1,1,1,1,1]:
        points =1    
    taple_hand =(points,sorted_list)
    print(taple_hand)
    return taple_hand





def check_winner(player , computer):
    if player > computer:
        return 'player'
    elif player < computer:
        return 'computer'
    elif player == computer:
        return 'draw'       















    