import random

from game_logic import (
    avarie,
    bon_vent,
    depart_retarde,
    detresse,
    draw_empty,
    encalmine,
    fin_davarie,
    has_been_played,
    kit_bricolage,
    panique_a_bord,
    protest,
    reparation,
    sauvetage,
    tacticien,
    vieux_loup_de_mer,
)
from setup import choose_game_lenght, set_order


class Players:
    def __init__(self, players) -> None:
        self._players = players
        for i, player in enumerate(self.players):
            player.id = i + 1
        num_players = len(self.players)
        self.game_length, self.round_len = choose_game_lenght(num_players)

    def __repr__(self) -> str:
        return repr(self.players)

    @property
    def players(self) -> list:
        return self._players

    @players.setter
    def players(self, value) -> None:
        self._players = value

class Player:

    def __init__(self, id: int, coskipper: bool | None = None,) -> None:
        self.skipper = input('Enter skipper name: ').capitalize().strip()
        self.coskipper = coskipper
        if coskipper:
            self.coskipper = input('Enter coskipper name: ').capitalize().strip()
        while True:
            try:
                self.age = int(input('Enter age: ')) if self.coskipper is None else int(input('Enter oldest age from the two of you: '))
                if self.age <= 0:
                    print('Invalid input. Please enter a valid positive integer.')
                else:
                    break
            except ValueError:
                print('Invalid input. Please enter a valid integer.')
        self.true_milles = 0
        self.temp_milles = 0
        self.status = 'Not Started'
        self.id = id
        self.jokers = []
        self.status_hold = []
        self.is_dr_master=False
        self.has_bv_during_dr=False
        self.remaining_distance = 0
        self.has_mistoufle = False

    def __repr__(self) -> str:
        if self.coskipper:
            return f"{self.skipper}/{self.coskipper} - {self.status} miles"
        return f"{self.skipper} - {self.status} miles"

    def __eq__(self, other) -> bool:
        return isinstance(other, Player) and (self.skipper == other.skipper and self.coskipper == other.coskipper and self.id == other.id)

    def __hash__(self) -> int:
        return hash(repr(self))

    def take_turn(self, playersClass: Players, *args) -> bool | None:
        round_len = playersClass.round_len if len(args) == 0 else args[0]
        card = input('Enter card: ').strip().lower()
        player = input('Enter card target (Enter for self): ').strip()
        while True:
            try:
                targ_id = self.id if player == '' else int(player)
                if targ_id < 1 or targ_id > len(playersClass.players):
                    print('Invalid target ID')
                    player = input('Enter card target (Enter for self): ').strip()
                else:
                    break
            except ValueError:
                print('Invalid input. Please enter a valid integer.')
                player = input('Enter card target (Enter for self): ').strip()
        if card.isdigit() and (self.status == 'Bon vent' or self.status == 'Protest'):
            miles = int(card)
            change = miles if self.temp_milles <= round_len else -miles
            self.true_milles += change
            self.temp_milles += change
        elif self.is_dr_master and card.isdigit() and self.has_bv_during_dr:
            miles = int(card)
            if (self.status == 'Encalmine' or 'Encalmine' in self.status_hold) or (self.status == 'Detresse' or 'Detresse' in self.status_hold):
                print('You cannot use Milles with your current status')
                return self.take_turn(playersClass, round_len)
            elif (self.status == 'Avarie' or 'Avarie' in self.status_hold) and miles > 50:
                print('Limited to 50 milles until you fix your Avarie!')
                return self.take_turn(playersClass, round_len)
            change = miles if self.temp_milles <= round_len else -miles
            self.true_milles += change
            self.temp_milles += change
            for p in playersClass.players:
                p.status = p.status_hold.pop(0)
            self.is_dr_master = False
        elif card.isdigit() and self.status == 'Avarie':
            miles = int(card)
            if miles > 50:
                print('Limited to 50 milles until you fix your Avarie!')
                return self.take_turn(playersClass, round_len)
            change = miles if self.temp_milles <= round_len else -miles
            self.true_milles += change
            self.temp_milles += change
        else:
            if card.isdigit():
                print('You cannot use Milles with your current status')
                return self.take_turn(playersClass, round_len)
            card1 = ''.join([c[0] for c in card.split()]) if ' ' in card else card
            if len(card1) > 4:
                card1 = card1[0]
            match card1.lower():
                case 'bv':
                    restart = bon_vent(self)
                    if restart:
                        return self.take_turn(playersClass, round_len)
                case 'pab':
                    restart = panique_a_bord(targ_id, playersClass, self)
                    if restart:
                        return self.take_turn(playersClass, round_len)
                case 'e':
                    restart = encalmine(targ_id, playersClass, self)
                    if restart == 'retry':
                        return self.take_turn(playersClass, round_len)
                    if restart == 'round_over':
                        return True
                case 'd':
                    restart = detresse(targ_id, playersClass, self)
                    if restart == 'retry':
                        return self.take_turn(playersClass, round_len)
                    if restart == 'round_over':
                        return True
                case 's':
                    restart = sauvetage(self)
                    if restart:
                        return self.take_turn(playersClass, round_len)
                case 'a':
                    restart = avarie(targ_id, playersClass, self)
                    if restart == 'retry':
                        return self.take_turn(playersClass, round_len)
                    if restart == 'round_over':
                        return True
                case 'fd' | 'fa':
                    restart = fin_davarie(self)
                    if restart:
                        return self.take_turn(playersClass, round_len)
                case 'p':
                    restart = protest(targ_id, playersClass, self)
                    if restart == 'retry':
                        return self.take_turn(playersClass, round_len)
                    if restart == 'round_over':
                        return True
                case 'r':
                    restart = reparation(self)
                    if restart:
                        return self.take_turn(playersClass, round_len)
                case 'dr':
                    restart = depart_retarde(self, playersClass)
                    if restart:
                        return self.take_turn(playersClass, round_len)
                case 't':
                    if not has_been_played('Tacticien', playersClass):
                        tacticien(self)
                    else:
                        print('You have already played Tacticien')
                        return self.take_turn(playersClass, round_len)
                case 'vldm':
                    if not has_been_played('Vieux loup de mer', playersClass):
                        vieux_loup_de_mer(self)
                    else:
                        print('You have already played Vieux loup de mer')
                        return self.take_turn(playersClass, round_len)
                case 'kb':
                    if not has_been_played('Kit Bricolage', playersClass):
                        kit_bricolage(self)
                    else:
                        print('You have already played Kit Bricolage')
                        return self.take_turn(playersClass, round_len)
                case '':
                    pass
                case _:
                    return self.take_turn(playersClass, round_len)
        draw = draw_empty()
        if draw:
            return draw

def player_has_won(players: list[Player], race_len: int) -> bool:
    for player in players:
        if player.true_milles == race_len:
            return True
    return False

def find_winner(players: list[Player], race_len: int, mile_type: str = 'true_milles') -> Player:
    highest_milles = 0
    winner = random.choice(players)
    if mile_type == 'temp_milles':
        for player in players:
            if player.temp_milles == race_len:
                return player
            elif player.temp_milles > highest_milles:
                highest_milles = player.temp_milles
                winner = player
            elif player.temp_milles == highest_milles:
                winner = [winner]
                winner.append(player)
    else:
        for player in players:
            if player.true_milles == race_len:
                return player
            elif player.true_milles > highest_milles:
                highest_milles = player.true_milles
                winner = player
    return winner if not isinstance(winner, list) else set_order(winner)[0]
