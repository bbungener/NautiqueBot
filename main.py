import os
import sys

from player_logic import Player, Players, player_has_won, player_won_round, find_winner
from setup import set_order, set_new_order
from display import pretty_print
from game_logic import draw_empty

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    player_list = []
    num_players = int(input('Enter Number of Players: '))
    if num_players <= 3:
        for i in range(num_players):
            print('\n--------------------------')
            print(f'Player {i+1}')
            player_list.append(Player(i+1))
            print('--------------------------')
    else:
        for i in range(num_players // 2):
            print('\n--------------------------')
            print(f'Player {i+1}')
            player_list.append(Player(i+1, True))
            print('--------------------------')
    player_list = set_order(player_list)
    players = Players(player_list)
    round = -1

    while not player_has_won(players.players, players.game_length):
        round += 1
        if round != 0:
            players.players = set_new_order(player_list)
        won_round = False
        game_finished = False
        while not (player_won_round(players.players, players.round_len) and won_round):
            for player in players.players:
                pretty_print(players.players)
                print()
                print(f'Player {player.id}\'s turn:')
                remaining_distance = players.game_length - (player.true_milles + player.temp_milles)
                if player.status == 'Panique':
                    player.status = player.status_hold.pop(0)
                    continue
                elif 'Panique' in player.status_hold:
                    player.status_hold.remove('Panique')
                    continue
                if remaining_distance <= players.round_len:
                    player.take_turn(players, remaining_distance)
                else:
                    player.take_turn(players, players.round_len)
                print()
                won_round = draw_empty()
                if player.temp_milles + player.true_milles == players.game_length:
                    won_round = True
                    game_finished = True
                if won_round:
                    break
        if game_finished:
            break
        winner = find_winner(players.players, players.round_len)
        pretty_print(players.players)
        print(f'Round {round} winner: {winner}\n')
        for p in players.players:
            p.true_milles += p.round_milles
            p.round_milles = 0
        input('Press Enter to continue...')

    winner = find_winner(players.players, players.game_length)
    pretty_print(players.players)
    print(f'Game Over! Final winner: {winner}')
    play_again = input('Play again? (y/n): ')
    if play_again.lower() == 'y':
        main()
    else:
        sys.exit()

if __name__=='__main__':
    main()
