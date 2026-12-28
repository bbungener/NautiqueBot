def find_oldest_player(player_list):
    best_age = 0
    best_i = -1
    for i, player in enumerate(player_list):
        if player.age > best_age:
            best_age = player.age
            best_i = i
    return best_i

def set_order(player_list):
    players = player_list
    for i, player in enumerate(players):
        if player.skipper == 'Cedric' or player.coskipper == 'Cedric':
            temp_players = players[:i] + players[i+1:]
            first_player = player
            oldest_i = None
            break
    else:
        first_player = None
        oldest_i = find_oldest_player(players)
        temp_players = players[oldest_i+1:] + players[:oldest_i]

    return [first_player] + temp_players if first_player else [players[oldest_i]] + temp_players

def choose_game_lenght(num_players):
    print()
    game_type = input('Enter game type (Normal/Vendee Globe/MiniTransat/Route du Rhum/Other): ').lower().strip()
    norm_lenght = 1000 if (num_players == 3 or num_players == 6) else 1500
    match game_type:
        case 'normal':
            return norm_lenght, norm_lenght
        case 'vendee globe':
            return 21600, norm_lenght
        case 'minitransat':
            return 4200, norm_lenght
        case 'route de rhum':
            return 3500, norm_lenght
        case 'other':
            return int(input('Enter race lenght: ')), norm_lenght
        case _:
            return choose_game_lenght(num_players)

def set_new_order(player_list):
    worst_player, i = find_worst_player(player_list)
    return [worst_player] + player_list[i+1:] + player_list[:i]

def find_worst_player(player_list):
    worst_score = float('inf')
    worst_i = -1
    for i, player in enumerate(player_list):
        if player.score < worst_score:
            worst_score = player.score
            worst_i = i
    return player_list[worst_i], worst_i
