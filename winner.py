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
    dic={}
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
    dic  ={}
    for i in range(0 ,len(listy)):
        number = listy[i]["val"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    numbers= []    
    for key ,val in dic.items():
        if len(val) == 1:
            numbers.append(key)
    if len(numbers) == 5:
        return numbers    
    return False        

def three_some(listy):
    if not all_one(listy):
        dic ={}
        for i in range(0 ,len(listy)):
            number = listy[i]["val"]
            if number not in dic:
                dic[number] = []
            dic[number].append(i)
        biger = 0
        two_units = 0
        for key ,val in dic.items():
            if len(val) == 3:
                bigger = key
            if len(val)  ==1:
                two_units +=1
        if biger >0 and two_units ==2:
            return [ biger ,two_units]
        return False            


                
        return True        
    return False    

def two_zug(listy):
    dic ={}
    for i in range(0 ,len(listy)):
        number = listy[i]["val"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    digits = []
    for key ,val in dic.items():
        digits.append(len(val))
    digits = sorted(digits)    
    return  digits == [1,2,2]

def  one_zug(listy): 
    dic={}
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
def check_two_zug(player):
    dic ={}
    for i in range(0 ,len(player)):
        number = player[i]["val"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    zug = []
    lonely =0
    for key ,val in dic.items():
        if len(val)==2:
            zug.append(key)
        if len(val) ==1:
            lonely ==key   
    return zug ,lonely

def check_one_zug(player):
    dic ={}
    for i in range(0 ,len(player)):
        number = player[i]["val"]
        if number not in dic:
            dic[number] = []
        dic[number].append(i)
    zug = 0
    lonely =[]
    for key ,val in dic.items():
        if len(val)==2:
            zug=key
        if len(val) == 1:
            lonely.append(key) 
    return zug 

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

    if all_one(player) and not all_one(computer):
        print("computer winn")
    if not all_one(player) and  all_one(computer):  
        print("player winn") 
          
    if  all_one(computer) and  all_one(player):
        nums_player =  sorted(all_one(player))
        nums_computer = sorted(all_one(computer))
        nums_player = nums_player[::-1]
        nums_computer = nums_computer[::-1]
        if nums_computer == nums_player:
            print("draw!")
            
        if nums_computer[0] > nums_player[0]:
            print("comoputer win strong card")
            
        elif  nums_computer[0]  < nums_player[0]:
                 print("player win strong card")
                 
    if three_some(player) and not three_some(computer):
        print("player win threesome")
    if not three_some(player) and  three_some(computer): 
        print("computer win with threesome")
    if three_some(player) and three_some(computer):
        p =three_some(player)
        c=  three_some(computer)
        if p[0] > c[0]:
            print("player win strong threesome")
        else:
            print("computer win strong threesome")    
    if two_zug(player) and not two_zug(computer):
        print("player win two zugg")
    if not two_zug(player) and two_zug(computer):
        print("computer win twozugg")
    if two_zug(player) and two_zug(computer):
        p = check_two_zug(player)
        c =check_two_zug(computer)
        maxp = max(p[0])
        maxc= max(c[0])
        if maxp >maxc:
            print("player winn two zug high")
        elif maxp < maxc:
             print("computer winn two zug high")
        else:
            if p[1] > c[1]:
                print("player winn stronger card")
            elif    p[1] < c[1]:
                print("computer winn stronger card")
            else:
                print("draww")    

    if one_zug(player)and one_zug(computer):
        p = check_one_zug(player)
        c= check_one_zug(computer)
        if p >c:
            print("player winn high zug one")
        elif p < c:
            print("computer winn high zug one")
        else:
           print("draw")




 

    


