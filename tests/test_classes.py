from src.base_classes import HonkGoose, WarGoose, Player, Casino, Chip, Goose

def test_player():
    player = Player('Ira', 100)
    assert player.balance == 100
    assert player.name == 'Ira'

def test_Goose():
    goose = Goose('goo', 4)
    assert goose.name == 'goo'
    assert goose.honk_volume == 4

def test_war_goose():
    war_goose = WarGoose('War_Goose', 10, 3)
    assert war_goose.name == 'War_Goose'
    assert war_goose.honk_volume == 10
    assert war_goose.power == 3
    player = Player('Ira', 100)
    war_goose.attack(player, 10)
    assert player.balance == 90

def test_honk_goose():
    honk_goose = HonkGoose('GoGo', 10, 15)
    assert honk_goose.name == 'GoGo'
    assert honk_goose.honk_volume == 10
    assert honk_goose.panic == 15
    player = Player('Ira', 100)
    player2 = Player('Irina', 70)
    lst = [player, player2]
    honk_goose(lst, 7)
    assert player.balance == 93
    assert player2.balance == 63

def test_chip():
    chip1 = Chip(12)
    assert chip1.value == 12
    chip2 = Chip(13)
    assert isinstance(chip2 + chip1, Chip)
    assert (chip1 + chip2).value == 25
    res = chip1 + 3
    assert isinstance(res, Chip)
    assert res.value == 15

def test_casino():
    casino = Casino()
    player = Player('Ira', 100)
    casino.player_register(player)
    assert player in casino.players
    assert casino.players_balances[player.name] == 100
    goose1 = WarGoose('goo1', 4, 3)
    casino.goose_war_register(goose1)
    assert goose1 in casino.gooses_war
    goose2 = HonkGoose('goo2', 4, 3)
    casino.goose_honk_register(goose2)
    assert goose2 in casino.gooses_honk
    # test win
    casino.win()
    res = player.balance
    assert casino.players_balances[player.name] > 100
    assert res > 100
    # test lose
    casino.lose()
    assert player.balance != res
    assert casino.players_balances[player.name] != res
    player.balance = 100
    casino.players_balances[player.name] = 100
    # test jackpot
    casino.jackpot()
    res = player.balance
    assert casino.players_balances[player.name] > 100
    assert res > 100
    # test war_goose_attack
    casino.war_goose_attack()
    assert player.balance < res
    assert casino.players_balances[player.name] < res
    res = player.balance
    # test honk_goose_attack
    player2 = Player('Lina', 100)
    casino.player_register(player2)
    casino.honk_goose_attack()
    assert player.balance < res
    assert casino.players_balances[player.name] < res
    assert player2.balance < 100
    assert casino.players_balances[player2.name] < 100

def test_casino_police():
    casino = Casino()
    player = Player('Ira', 100)
    casino.player_register(player)
    player2 = Player('Jenny', 100)
    casino.player_register(player2)
    goose1 = WarGoose('goo1', 4, 3)
    goose2 = WarGoose('goo2', 4, 3)
    casino.goose_war_register(goose1)
    casino.goose_war_register(goose2)
    casino.gooses_balances_war[goose1] = 100
    casino.gooses_balances_war[goose2] = 100
    casino.police()
    assert player.balance > 100
    assert player2.balance > 100
    assert casino.gooses_balances_war[goose1] < 100
    assert casino.gooses_balances_war[goose2] < 100


def test_casino_errors():
    casino = Casino()
    player = Player('Ira', 0)
    goose1 = WarGoose('goo1', 4, 3)
    casino.goose_war_register(goose1)
    casino.player_register(player)
    goose2 = HonkGoose('goo2', 4, 3)
    casino.goose_honk_register(goose2)
    assert player in casino.players
    casino.lose()
    assert player not in casino.players
