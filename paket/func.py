import random
def create_paket():
    paket =[]
    colors =["H","A","C","D"]
    numbers =[ 2,3,4,5,6,7,8,9,10,"J","Q","K","As"]
    for color in colors:
        val =2
        for number in  numbers:
            card = {"num" : number ,"color":color, "val" : val }
            paket.append(card)
            val += 1
    return paket

        
    
def shufl_paket(packet):
    paket = random.shuffle(packet)
    return packet

def part_paket(paket):
    computer =[]
    player =[]
    for i in range(5):
        computer.append(paket.pop())
        player.append(paket.pop())
    return player ,computer

