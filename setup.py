def find_oldest_player(player_list: list) -> int:
    best_age = 0
    best_i = -1
    for i, player in enumerate(player_list):
        if player.age > best_age:
            best_age = player.age
            best_i = i
    return best_i

def set_order(player_list: list) -> list:
    players = player_list
    for i, player in enumerate(players):
        if player.skipper == 'Cedric' or player.coskipper == 'Cedric':
            temp_players = players[:i] + players[i+1:]
            first_player = player
            oldest_i = 0
            break
    else:
        first_player = None
        oldest_i = find_oldest_player(players)
        temp_players = players[oldest_i+1:] + players[:oldest_i]

    return [first_player] + temp_players if first_player else [players[oldest_i]] + temp_players

def choose_game_lenght(num_players: int) -> tuple[int, int]:
    print()
    game_type = input('Enter game type (Normal/Vendee Globe/MiniTransat/Route du Rhum/Other): ').lower().strip()
    game_type = ''.join([c[0] for c in game_type.split()]) if ' ' in game_type else game_type
    if len(game_type) > 3:
        game_type = game_type[0]
    norm_lenght = 1000 if (num_players == 3 or num_players == 6) else 1500
    match game_type:
        case 'n':
            return norm_lenght, norm_lenght
        case 'vg':
            return 21600, norm_lenght
        case 'm':
            return 4200, norm_lenght
        case 'rdr':
            return 3500, norm_lenght
        case 'o':
            while True:
                try:
                    return int(input('Enter race lenght: ')), norm_lenght
                except ValueError:
                    print('Invalid input. Please enter a valid integer.')
        case _:
            return choose_game_lenght(num_players)

def set_new_order(player_list: list) -> list:
    worst_player, i = find_worst_player(player_list)
    return [worst_player] + player_list[i+1:] + player_list[:i]

def find_worst_player(player_list: list) -> tuple:
    worst_score = float('inf')
    worst_i = -1
    for i, player in enumerate(player_list):
        if player.temp_milles < worst_score:
            worst_score = player.temp_milles
            worst_i = i
        elif player.temp_milles == worst_score:
            if isinstance(worst_i, int):
                worst_i = [worst_i]
            worst_i.append(i)
    if isinstance(worst_i, list):
        temp_list = [player_list[index] for index in worst_i]
        worst_player = set_order(temp_list)[0]
        return worst_player, player_list.index(worst_player)
    return player_list[worst_i], worst_i
