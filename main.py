from random import random
from show.func import *
from paket.func import *
from logic.func import *




points_player = 0
points_computer = 0


def play_game():
    round = 1
    while round <= 10:
        show_start(round)
        paket =create_paket()
        paket = shufl_paket(paket)
        player ,computer = part_paket(paket)
        show_player_hand(player)
        change = chosse_player()
        if change:
            player = player_turn(player,paket)
            show_new_hand(player)
        if not computer_flash(computer):
            computer = computer_turn(computer ,paket)

        print(f'computer:{computer} ,  player: {player}')    
        # winner = check_winer(computer ,player)
        # print(winer)    


            
        



            

        
        break
        # player_turn()
        


        round +=1
play_game()