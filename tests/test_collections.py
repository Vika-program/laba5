import pytest
from src.my_collections import PlayerCollection, CasinoBalance
from src.base_classes import Player

def test_PlayerCollection():
    players = PlayerCollection()
    player1 = Player('Inna', 10)
    player3 = Player('Liza', 10)
    player4 = Player('Natalia', 10)
    player2 = Player('Jim', 10)
    players.add(player1)
    players.add(player2)
    players.add(player3)
    assert 'Inna' in players
    assert 'Jim' in players
    assert 'Liza' in players
    players.remove(player2)
    assert 'Jim' not in players
    assert len(players) == 2
    assert players[0].name == 'Inna'
    players.add(player4)
    slice_result = players[1:3]
    assert isinstance(slice_result, PlayerCollection)
    assert len(slice_result) == 2
    assert slice_result[0].name == 'Liza'
    assert slice_result[1].name == 'Natalia'

def test_PlayerCollection_errors():
    players = PlayerCollection()
    with pytest.raises(Exception):
        players.remove('Inna')
    players.add('Liza')
    with pytest.raises(Exception):
        players.remove('Kirill')

def test_CasinoBalance():
    players_balances = CasinoBalance()
    players_balances.add('Jim', 20)
    players_balances.add('Liza', 30)
    players_balances.add('Natalia', 25)
    assert len(players_balances) == 3
    assert players_balances['Jim'] == 20
    assert players_balances['Liza'] == 30
    assert players_balances['Natalia'] == 25
    players_balances.remove('Jim')
    players_balances['Natalia'] = 0
    assert players_balances['Natalia'] == 0

def test_CasinoBalance_errors():
    players_balances = CasinoBalance()
    with pytest.raises(Exception):
        players_balances.remove('Jim')
    players_balances.add('Liza', 30)
    with pytest.raises(Exception):
        players_balances.remove('Jim')
