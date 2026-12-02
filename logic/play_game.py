from random import random
from show.func import *
from paket.func import *
from logic.func import *
from logic.new_winer import *





def play_game():
    points_player = 0
    points_computer = 0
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
        computer_taple = taple_hand(computer) 
        player_taple = taple_hand(player) 
        winner =  check_winner(player_taple , computer_taple)
        if winner == 'player':
            points_player  +=1
            show_round(player ,computer , winner ,round ,points_player ,points_computer)
        elif winner == 'computer':
            points_computer +=1
            show_round(player ,computer , winner ,round ,points_player , points_computer)   

        elif  winner == 'draw':
            show_round(player ,computer , winner ,round ,points_player , points_computer)


        if points_player >=6:
            print(f"player win {points_player} vicyory from  10")
            break
        elif points_computer>=6:    
            print(f"computer win {points_computer} vicyory from  10")
            break
             
        round +=1