import os
import subprocess
import sys

from display import pretty_print
from player_logic import Player, Players, find_winner, player_has_won
from setup import set_new_order, set_order


def main() -> None:
    subprocess.run('cls' if os.name == 'nt' else 'clear', check=False)
    player_list = []
    while True:
        try:
            num_players = int(input('\033[1;37;40mEnter Number of Players: \033[0m'))
        except ValueError:
            print('\033[1;37;40mInvalid input. Please enter a valid integer.\033[0m')
            continue

        if num_players == 5 or num_players > 6 or num_players < 1:
            print('\033[1;37;40mInvalid number of players. Please enter between 1 and 6, not 5.\033[0m')
            continue
        break

    if num_players <= 3:
        for i in range(num_players):
            print('\n--------------------------')
            print(f'\033[1;34;40mPlayer {i+1}\033[0m')
            player_list.append(Player(i+1))
            print('--------------------------')
    else:
        for i in range(num_players // 2):
            print('\n--------------------------')
            print(f'\033[1;34;40mPlayer {i+1}\033[0m')
            player_list.append(Player(i+1, True))
            print('--------------------------')
    player_list = set_order(player_list)
    players = Players(player_list)
    round = -1

    while not player_has_won(players.players, players.game_length):
        round += 1
        if round != 0:
            players.players = set_new_order(player_list)
            for p in players.players:
                p.temp_milles = 0
                p.status_hold = []
                p.status = 'Not Started'
                p.has_bv_during_dr = False
                p.jokers = []
                p.is_dr_master = False
                p.has_mistoufle = False
        won_round = False
        game_finished = False
        for p in players.players:
            p.remaining_distance = players.game_length - (p.true_milles)
        while not won_round:
            for player in players.players:
                pretty_print(players.players)
                print()
                name = f'{player.skipper}/{player.coskipper}' if player.coskipper else f'{player.skipper}'
                print(f'\033[1;34;40m{name}\'s turn:\033[0m')
                if player.status == 'Panique':
                    player.status = player.status_hold.pop(0)
                    continue
                elif 'Panique' in player.status_hold:
                    player.status_hold.remove('Panique')
                    continue
                if player.remaining_distance <= players.round_len:
                    won_round = player.take_turn(players, player.remaining_distance)
                else:
                    won_round = player.take_turn(players, players.round_len)
                print()
                if any(p.true_milles == players.game_length for p in players.players):
                    won_round = True
                    if not (any(p.status == 'Protest' or 'Protest' in p.status_hold for p in players.players)):
                        game_finished = True
                elif any(p.temp_milles == players.round_len for p in players.players):
                    won_round = True
                if won_round or game_finished:
                    break
        if game_finished:
            break
        for player in players.players:
            if player.status == 'Protest' or 'Protest' in player.status_hold:
                player.true_milles -= player.temp_milles
                player.temp_milles = 0
        winner = find_winner(players.players, players.round_len, 'temp_milles')
        pretty_print(players.players)
        winner_name = f"{winner.skipper}" + (f" & {winner.coskipper}" if winner.coskipper else "")
        print(f'\033[1;36;40mRound {round} winner: {winner_name}\n\033[0m')

        input('Press Enter to continue...')

    for player in players.players:
        if player.status == 'Protest' or 'Protest' in player.status_hold:
            player.true_milles -= player.temp_milles
            player.temp_milles = 0
    winner = find_winner(players.players, players.game_length)
    pretty_print(players.players)
    winner_name = f"{winner.skipper}" + (f" & {winner.coskipper}" if winner.coskipper else "")
    print(f'\033[1;33;40mGame Over! Final winner: {winner_name}\033[0m')
    play_again = input('\033[1mPlay again? (y/n): \033[0m')
    if play_again.lower() == 'y':
        main()
    else:
        sys.exit()

if __name__=='__main__':
    main()
