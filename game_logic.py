def draw_empty():
    return input('Is the draw pile empty? (y/N): ').lower() == 'y'

def has_been_played(joker, playerClass):
    for player in playerClass.players:
        if joker in player.jokers:
            return True
    return False

def mistoufle_check(player, joker, playerClass):
    if has_been_played(joker, playerClass):
        return
    has_joker = input(f'Does {player.skipper} have a {joker} joker? (y/N): ').lower() == 'y'
    if has_joker:
        print(f'{player.skipper} has a Mistoufle!')
        round_len = playerClass.round_len
        player.temp_milles = 300 + player.temp_milles if player.temp_milles <= round_len else player.temp_milles - 300
        player.take_turn(playerClass)

def bon_vent(self):
    if self.status == 'Not Started' or self.status =='Encalmine':
        self.status = 'Bon vent'
        self.has_bv_during_dr = True
    elif self.status == 'Depart Retardé':
        self.has_bv_during_dr = True
    else:
        print('You cannot receive Bon Vent')
        return True

def panique_a_bord(target_id, playerClass, self):
    if target_id == self.id:
        print('You cannot target your own ship')
        return True
    for player in playerClass.players:
        if player.id == target_id:
            player.status_hold.insert(0, player.status)
            if player.status == 'Bon vent':
                player.status = 'Panique'
            else:
                player.status_hold.insert(0, 'Panique')

def encalmine(target_id, playerClass, self):
    if target_id == self.id:
        print('You cannot target your own ship')
        return True
    for player in playerClass.players:
        if player.id == target_id:
            if 'Tacticien' in player.jokers:
                print(f'{player.skipper} has the Tacticien, you cannot use this card!')
                return True
            mistoufle_check(player, 'Tacticien', playerClass)
            if player.status == 'Bon vent':
                player.status = 'Encalmine'
            else:
                player.status_hold.insert(0, 'Encalmine')

def detresse(target_id, playerClass, self):
    if target_id == self.id:
        print('You cannot target your own ship')
        return True
    for player in playerClass.players:
        if player.id == target_id:
            if 'Vieux loup de mer' in player.jokers:
                print(f'{player.skipper} has the Vieux loup de mer, you cannot use this card!')
                return True
            mistoufle_check(player, 'Vieux loup de mer', playerClass)
            if player.status == 'Bon vent':
                player.status = 'Detresse'
            else:
                player.status_hold.insert(0, 'Detresse')

def sauvetage(self):
    if self.status == 'Detresse':
        self.status = 'Bon vent'
    elif 'Detresse' in self.status_hold:
        self.status_hold.remove('Detresse')
    else:
        print('You have no Detresse to rescue')
        return True


def avarie(target_id, playerClass, self):
    if target_id == self.id:
        print('You cannot target your own ship')
        return True
    for player in playerClass.players:
        if player.id == target_id:
            if 'Kit Bricolage' in player.jokers:
                print(f'{player.skipper} has the Kit Bricolage, you cannot use this card!')
                return True
            mistoufle_check(player, 'Kit Bricolage', playerClass)
            if player.status == 'Bon vent':
                player.status = 'Avarie'
            else:
                player.status_hold.insert(0, 'Avarie')

def protest(target_id, playerClass, self):
    if target_id == self.id:
        print('You cannot protest yourself')
        return True
    for player in playerClass.players:
        if player.id == target_id:
            if 'Tacticien' in player.jokers:
                print(f'{player.skipper} has the Tacticien, you cannot use this card!')
                return True
            mistoufle_check(player, 'Tacticien', playerClass)
            if player.status == 'Bon vent':
                player.status = 'Protest'
            else:
                player.status_hold.insert(0, 'Protest')

def reparation(self):
    if self.status == 'Protest':
        self.status = 'Bon vent'
    elif 'Protest' in self.status_hold:
        self.status_hold.remove('Protest')
    else:
        print('You have no Protest to repair')
        return True

def tacticien(self):
    if self.status == 'Protest' or self.status == 'Encalmine':
        self.status = 'Bon vent'
    elif 'Protest' in self.status_hold:
        self.status_hold.remove('Protest')
    elif 'Encalmine' in self.status_hold:
        self.status_hold.remove('Encalmine')
    self.jokers.append('Tacticien')

def vieux_loup_de_mer(self):
    if self.status == 'Detresse':
        self.status = 'Bon vent'
    elif 'Detresse' in self.status_hold:
        self.status_hold.remove('Detresse')
    self.jokers.append('Vieux loup de mer')


def kit_bricolage(self):
            if self.status == 'Avarie':
                self.status = 'Bon vent'
            elif 'Avarie' in self.status_hold:
                self.status_hold.remove('Avarie')
            self.jokers.append('Kit Bricolage')


def depart_retarde(self, playerClass):
    for player in playerClass.players:
        if player.temp_milles > 0:
            print('Milles placed, discard and take another card')
            return True
    for player in playerClass.players:
        player.status_hold.insert(0, player.status)
        player.status = 'Depart Retardé'
    self.is_dr_master = True

def fin_davarie(self):
    if self.status == 'Avarie':
        self.status = 'Bon vent'
    elif 'Avarie' in self.status_hold:
        self.status_hold.remove('Avarie')
    else:
        print('You have no Avarie to repair')
        return True
