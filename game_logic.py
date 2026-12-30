from collections import Counter


def draw_empty() -> bool:
    return input('Is the draw pile empty? (y/N): ').lower() == 'y'

def has_been_played(joker: str, playerClass) -> bool:
    for player in playerClass.players:
        if joker in player.jokers:
            return True
    return False

def bon_vent_check(status_hold: list) -> bool:
    counts = Counter(status_hold)
    return (len(counts) == 1 and list(counts.keys()) == ['Bon vent']) or (len(counts) == 0)

def remove_status(player, status: str) -> None:
    if status in player.status_hold:
        player.status_hold.remove(status)
    elif player.status == status and (bon_vent_check(player.status_hold)):
        player.status = 'Bon vent'
    elif player.status == status:
        player.status = player.status_hold.pop(0)

def remove_status_from_joker(player, joker: str) -> None:
    match joker:
        case 'Vieux loup de mer':
            while player.status == 'Detresse' or 'Detresse' in player.status_hold:
                remove_status(player, 'Detresse')
        case 'Tacticien':
            while player.status == 'Encalmine' or 'Encalmine' in player.status_hold:
                remove_status(player, 'Encalmine')
            while player.status == 'Protest' or 'Protest' in player.status_hold:
                remove_status(player, 'Protest')
        case 'Kit Bricolage':
            while player.status == 'Avarie' or 'Avarie' in player.status_hold:
                remove_status(player, 'Avarie')
        case _:
            pass

def mistoufle_check(player, joker: str, playerClass) -> bool | None:
    if has_been_played(joker, playerClass):
        return False
    has_joker = input(f'Does {player.skipper} have a {joker} joker? (y/N): ').lower() == 'y'
    if has_joker:
        print(f'{player.skipper} has a Mistoufle!')
        round_len = min(playerClass.round_len, player.remaining_distance)
        change = 300 if player.temp_milles <= round_len else -300
        player.true_milles += change
        player.temp_milles += change
        player.jokers.append(joker)
        remove_status_from_joker(player, joker)
        player.has_mistoufle = True
        if player.temp_milles == playerClass.round_len:
            return True
        if player.true_milles == playerClass.game_length:
            return True
        return player.take_turn(playerClass, round_len)

def bon_vent(self) -> bool | None:
    if self.status == 'Not Started' or self.status =='Encalmine' or 'Not Started' in self.status_hold or 'Encalmine' in self.status_hold:
        if self.status == 'Depart Retardé' or 'Depart Retardé' in self.status_hold:
            remove_status(self, 'Not Started')
        else:
            remove_status(self, self.status) if self.status == 'Not Started' else remove_status(self, 'Encalmine')
        self.status_hold.append('Bon vent')
        self.has_bv_during_dr = True
    elif self.status == 'Depart Retardé' or 'Depart Retardé' in self.status_hold:
        self.has_bv_during_dr = True
        remove_status(self, 'Not Started')
        self.status_hold.append('Bon vent')
    else:
        print('You cannot receive Bon Vent')
        return True

def panique_a_bord(target_id: int, playerClass, self) -> bool | None:
    if target_id == self.id:
        print('You cannot target your own ship')
        return True
    for player in playerClass.players:
        if player.id == target_id:
            if player.status == 'Bon vent':
                player.status_hold.insert(0, player.status)
                player.status = 'Panique'
            else:
                player.status_hold.insert(0, 'Panique')

def encalmine(target_id: int, playerClass, self) -> str | bool | None:
    if target_id == self.id:
        print('You cannot target your own ship')
        return 'retry'
    for player in playerClass.players:
        if player.id == target_id:
            retry = mistoufle_check(player, 'Tacticien', playerClass)
            if retry:
                return 'round_over'
            if player.true_milles == playerClass.game_length:
                return True
            if player.temp_milles == playerClass.round_len:
                return True
            if 'Tacticien' in player.jokers and not player.has_mistoufle:
                print(f'{player.skipper} has the Tacticien, you cannot use this card!')
                return 'retry'
            if player.has_mistoufle:
                player.has_mistoufle = False
                return player.has_mistoufle
            if player.status == 'Bon vent':
                player.status = 'Encalmine'
            else:
                player.status_hold.insert(0, 'Encalmine')


def detresse(target_id: int, playerClass, self) -> str | bool | None:
    if target_id == self.id:
        print('You cannot target your own ship')
        return 'retry'
    for player in playerClass.players:
        if player.id == target_id:
            retry = mistoufle_check(player, 'Vieux loup de mer', playerClass)
            if retry:
                return 'round_over'
            if player.true_milles == playerClass.game_length:
                return True
            if player.temp_milles == playerClass.round_len:
                return True
            if 'Vieux loup de mer' in player.jokers and not player.has_mistoufle:
                print(f'{player.skipper} has the Vieux loup de mer, you cannot use this card!')
                return 'retry'
            if player.has_mistoufle:
                player.has_mistoufle = False
                return player.has_mistoufle
            if player.status == 'Bon vent':
                player.status = 'Detresse'
            else:
                player.status_hold.insert(0, 'Detresse')

def sauvetage(self) -> bool | None:
    if self.status == 'Detresse' or 'Detresse' in self.status_hold:
        remove_status(self, 'Detresse')
    else:
        print('You have no Detresse to rescue')
        return True


def avarie(target_id: int, playerClass, self) -> str | bool | None:
    if target_id == self.id:
        print('You cannot target your own ship')
        return 'retry'
    for player in playerClass.players:
        if player.id == target_id:
            retry = mistoufle_check(player, 'Kit Bricolage', playerClass)
            if retry:
                return 'round_over'
            if player.true_milles == playerClass.game_length:
                return True
            if player.temp_milles == playerClass.round_len:
                return True
            if 'Kit Bricolage' in player.jokers and not player.has_mistoufle:
                print(f'{player.skipper} has the Kit Bricolage, you cannot use this card!')
                return 'retry'
            if player.has_mistoufle:
                player.has_mistoufle = False
                return player.has_mistoufle
            if player.status == 'Bon vent':
                player.status = 'Avarie'
            else:
                player.status_hold.insert(0, 'Avarie')

def protest(target_id: int, playerClass, self) -> str | bool | None:
    if target_id == self.id:
        print('You cannot protest yourself')
        return 'retry'
    for player in playerClass.players:
        if player.id == target_id:
            retry = mistoufle_check(player, 'Tacticien', playerClass)
            if retry:
                return 'round_over'
            if player.true_milles == playerClass.game_length:
                return True
            if player.temp_milles == playerClass.round_len:
                return True
            if 'Tacticien' in player.jokers and (not player.has_mistoufle):
                print(f'{player.skipper} has the Tacticien, you cannot use this card!')
                return 'retry'
            if player.has_mistoufle:
                player.has_mistoufle = False
                return player.has_mistoufle
            if player.status == 'Bon vent':
                player.status = 'Protest'
            else:
                player.status_hold.insert(0, 'Protest')

def reparation(self) -> bool | None:
    if self.status == 'Protest' or 'Protest' in self.status_hold:
        remove_status(self, 'Protest')
    else:
        print('You have no Protest to repair')
        return True

def tacticien(self) -> None:
    remove_status_from_joker(self, 'Tacticien')
    self.jokers.append('Tacticien')

def vieux_loup_de_mer(self) -> None:
    remove_status_from_joker(self, 'Vieux loup de mer')
    self.jokers.append('Vieux loup de mer')


def kit_bricolage(self) -> None:
    remove_status_from_joker(self, 'Kit Bricolage')
    self.jokers.append('Kit Bricolage')


def depart_retarde(self, playerClass) -> bool | None:
    for player in playerClass.players:
        if player.temp_milles > 0:
            print('Milles placed, discard and take another card')
            return True
    for player in playerClass.players:
        player.status_hold.insert(0, player.status)
        player.status = 'Depart Retardé'
    self.is_dr_master = True

def fin_davarie(self) -> bool | None:
    if self.status == 'Avarie' or 'Avarie' in self.status_hold:
        remove_status(self, 'Avarie')
    else:
        print('You have no Avarie to repair')
        return True
