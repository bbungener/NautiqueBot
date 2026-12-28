from game_logic import bon_vent, has_been_played, panique_a_bord, encalmine, detresse, sauvetage, avarie, fin_davarie, protest, reparation, depart_retarde, tacticien, vieux_loup_de_mer, kit_bricolage
from setup import choose_game_lenght

class Player:
    def __init__(self, id, coskipper = None,):
        self.skipper = input('Enter skipper name: ').capitalize().strip()
        self.coskipper = coskipper
        if coskipper:
            self.coskipper = input('Enter coskipper name: ').capitalize().strip()
        self.age = int(input('Enter age: ')) if not coskipper else int(input('Enter oldest age of the two: '))
        self.true_milles = 0
        self.temp_milles = 0
        self.status = 'Not Started'
        self.id = id
        self.jokers = []
        self.status_hold = []
        self.is_dr_master=False
        self.has_bv_during_dr=False

    def __repr__(self):
        if self.coskipper:
            return f"{self.skipper}/{self.coskipper} - {self.status} miles"
        return f"{self.skipper} - {self.status} miles"

    def __hash__(self):
        return hash((self.skipper, self.coskipper))

    def __eq__(self, other):
        if not isinstance(other, Player):
            return False
        return (self.skipper, self.coskipper) == (other.skipper, other.coskipper) and self.true_milles == other.true_milles

    def __lt__(self, other):
        if not isinstance(other, Player):
            return False
        return self.true_milles < other.true_milles

    def __gt__(self, other):
        if not isinstance(other, Player):
            return False
        return self.true_milles > other.true_milles

    def take_turn(self, playersClass, *args):
        round_len = playersClass.round_len if len(args) == 0 else args[0]
        card = input('Enter card: ').strip().lower()
        player = input('Enter card target (Enter for self): ').strip()
        targ_id = self.id if player == '' else int(player)
        if card.isdigit() and self.status == 'Bon vent' or self.status == 'Protest':
            miles = int(card)
            self.temp_milles = miles + self.temp_milles if self.temp_milles <= round_len else self.temp_milles - miles
        elif self.is_dr_master and card.isdigit() and self.has_bv_during_dr:
            miles = int(card)
            self.temp_milles = miles + self.temp_milles if self.temp_milles <= round_len else self.temp_milles - miles
            for p in playersClass.players:
                p.status = p.status_hold
                p.status_hold = None
            self.is_dr_master = False
        elif card.isdigit() and self.status == 'Avarie':
            miles = int(card)
            self.temp_milles = (miles + self.temp_milles if self.temp_milles <= round_len else self.temp_milles - miles) if miles <= 50 else 0
            if miles > 50:
                print('Limited to 50 milles until you fix your Avarie!')
                self.take_turn(playersClass)
                return
        else:
            if card.isdigit():
                print('You cannot use Milles with your current status')
                self.take_turn(playersClass)
                return
            card = ''.join([c[0] for c in card.split(' ')]) if ' ' in card else card
            match card.lower():
                case 'bv':
                    restart = bon_vent(self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'pab':
                    panique_a_bord(targ_id, playersClass, self)
                case 'e':
                    restart = encalmine(targ_id, playersClass, self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'd':
                    restart = detresse(targ_id, playersClass, self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 's':
                    restart = sauvetage(self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'a':
                    restart = avarie(targ_id, playersClass, self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'fd':
                    restart = fin_davarie(self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'p':
                    restart = protest(targ_id, playersClass, self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'r':
                    restart = reparation(self)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 'dr':
                    restart = depart_retarde(self, playersClass)
                    if restart:
                        self.take_turn(playersClass)
                        return
                case 't':
                    if not has_been_played('Tacticien', playersClass):
                        tacticien(self)
                    else:
                        print('You have already played Tacticien')
                        self.take_turn(playersClass)
                        return
                case 'vldm':
                    if not has_been_played('Vieux loup de mer', playersClass):
                        vieux_loup_de_mer(self)
                    else:
                        print('You have already played Vieux loup de mer')
                        self.take_turn(playersClass)
                        return
                case 'kb':
                    if not has_been_played('Kit Bricolage', playersClass):
                        kit_bricolage(self)
                    else:
                        print('You have already played Kit Bricolage')
                        self.take_turn(playersClass)
                        return
                case '':
                    pass
                case _:
                    self.take_turn(playersClass)
                    return

class Players:
    def __init__(self, players):
        self._players = players
        for i, player in enumerate(self.players):
            player.id = i + 1
        num_players = len(self.players)
        self.game_length, self.round_len = choose_game_lenght(num_players)

    def __repr__(self):
        return repr(self.players)

    @property
    def players(self):
        return self._players

    @players.setter
    def players(self, value):
        self._players = value

def player_has_won(players, race_len):
    for player in players:
        if player.true_milles == race_len:
            return True
    return False

def player_won_round(players, race_len):
    for player in players:
        if player.temp_milles == race_len:
            return True
    return False

def find_winner(players, race_len):
    for player in players:
        if player.true_milles == race_len:
            return player
    return None
