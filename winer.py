def quary_hand(listy):
    dic ={}
    for i in range(0 ,len(listy)):
        number = listy[i]["num"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    quater =0
    unit =0    
    for key ,val in dic.items():
        if len(val) == 4:
            quater = key
        if len(val) ==1:
            unit = key 
    if quater > 0 and unit > 0:
        return [quater,unit]           
    return False               
            

def  full_house_hand(listy):
    for i in range(0 ,len(listy)):
        number = listy[i]["num"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    for key ,val in dic.items():
        three = 0
        two =0
        if len(val) == 3:
            three = key
        if len(val) == 2:
            two = key
    if three >0 and two >0:
        return [three ,two]
    return False   

def flash_hand(listy):
    colors =[]
    for card in listy:
        colors.append(card["color"])
    if len(colors) == 1:
        return True
    return False

def all_one(listy):
    for i in range(0 ,len(listy)):
        number = listy[i]["num"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    for key ,val in dic.items():
        if len(val) in [2,3,4]:
            return False
    return True        

def three_some(listy):
    if not all_one(listy):
        for i in range(0 ,len(listy)):
            number = listy[i]["num"]
            if number not in dic:
                dic[number] = []
            dic[number].append(i)
        for key ,val in dic.items():
            if len(val) == 4 or len(val)==2:
                return False
        return True        
    return False    

def two_zug(listy):
    for i in range(0 ,len(listy)):
        number = listy[i]["num"]
        if number not in dic:
            dic[number] = []
            dic[number].append(i)
        digits = []
        for key ,val in dic.items():
            digits.append(len(val))
        digits =sorted(digits)    
        return  digits == [1,2,2]

def  one_zug(listy): 
    for i in range(0 ,len(listy)):
        number = listy[i]["num"]
        if number not in dic:
            dic[number] = []
            dic[number].append(i)
        digits = []
        for key ,val in dic.items():
            digits.append(len(val))
        digits =sorted(digits)    
        return  digits == [1,1,1,2]

def  check_winer(computer ,player):
    if quary_hand(player) and not quary_hand(computer):
        print("player win with query")
    if quary_hand(player) and  quary_hand(computer):
        p= quary_hand(player)
        c=quary_hand(computer)
        if p[0] > c[0]:
            print("player win wuth strong quaarey")
        elif   p[0] < c[0]:
            print("computer  win wuth strong quaarey")
    if not quary_hand(player) and quary_hand(computer):
        print("computer win with quaryy")
    
    if full_house_hand(player)and not full_house_hand(computer):
        print("player win full house")
    if full_house_hand(computer) and not full_house_hand(player):
        print("computer win wuth fullhouse")
    if full_house_hand(player) and full_house_hand(computer):
        p= full_house_hand(player)
        c= full_house_hand(computer)
        if c[0] >p[0]:
            print("computer win with strong fullhuese")
        else:
            print("player win with strong fullhouse")
    
    if  all_one(computer) and  all_one(player):
        




    # if three_some(player) and not three_some(computer):
    #     print("player win thresome")
    # if three_some(computer) and not three_some(player):
    #     print("computer win with threesome")
    if  all_one(computer) and  three_some(player):  



    

