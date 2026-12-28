import os

def pretty_print(ordered_players):
    os.system('cls' if os.name == 'nt' else 'clear')
    max_chars = max(12, max_chr(ordered_players))
    print('Name'.center(max_chars), end=' | ')
    for player in ordered_players:
        print(f"{str(player.skipper).center(max_chars)}/{str(player.coskipper).center(max_chars) if player.coskipper else ''}".strip('/'), end=' | ') if player.coskipper else print(f"{str(player.skipper).center(max_chars)}", end=' | ')
    print()
    print('Player ID'.center(max_chars), end=' | ')
    for player in ordered_players:
        print(f"{str(player.id).center(max_chars)}", end=' | ')
    print()
    print('True Milles'.center(max_chars), end=' | ')
    for player in ordered_players:
        print(f"{str(player.true_milles).center(max_chars)}", end=' | ')
    print()
    print('Round Milles'.center(max_chars), end=' | ')
    for player in ordered_players:
        print(f"{str(player.temp_milles).center(max_chars)}", end=' | ')
    print()
    print('Status'.center(max_chars), end=' | ')
    for player in ordered_players:
        print(f"{str(player.status).center(max_chars)}", end=' | ')
    print()

def max_chr(ordered_players):
    max_name = max(len(str(player.skipper)) + len(str(player.coskipper)) if player.coskipper else len(str(player.skipper)) for player in ordered_players)
    max_status = max(len(str(player.status)) for player in ordered_players)
    return max(max_name, max_status)
