from src.base_classes import HonkGoose, WarGoose, Player, Casino
import random
from termcolor import colored


def simulation(steps: int, seed: int | None = None) -> None:
    """
    Симуляция казино
    :param steps: количество шагов
    :param seed: seed (просто какое-то число)
    :return: None
    """
    casino = Casino()
    player1 = Player('Anna', 200)
    player2 = Player('Igor', 200)
    player3 = Player('Vika', 200)
    player4 = Player('Kira', 200)
    player5 = Player('Nika', 200)
    player6 = Player('Liza', 200)
    casino.player_register(player1)
    casino.player_register(player2)
    casino.player_register(player3)
    casino.player_register(player4)
    casino.player_register(player5)
    casino.player_register(player6)
    goose1 = WarGoose('Goose1', 12, 2)
    goose2 = WarGoose('Goose2', 4, 7)
    goose3 = WarGoose('Goose3', 3, 8)
    goose4 = HonkGoose('Goose4', 3, 12)
    goose5 = HonkGoose('Goose5', 6, 7)
    goose6 = HonkGoose('Goose6', 3, 11)
    casino.goose_war_register(goose1)
    casino.goose_war_register(goose2)
    casino.goose_war_register(goose3)
    casino.goose_honk_register(goose4)
    casino.goose_honk_register(goose5)
    casino.goose_honk_register(goose6)
    events = [casino.win, casino.lose, casino.honk_goose_attack, casino.war_goose_attack,
              casino.jackpot, casino.gooses_union, casino.police]
    if seed:
        random.seed(seed)
    for i in range(steps):
        print(f"\nХод {i + 1}")
        if casino.players:
            random.choice(events)()
        else:
            print("У всех игроков закончились деньги")
            break
    print(colored("РЕЗУЛЬТАТЫ:", 'yellow'))
    for player in casino.players_balances:
        print(f"{player} : {casino.players_balances[player]}")
    for war_goose in casino.gooses_balances_war:
        print(f"{war_goose} : {casino.gooses_balances_war[war_goose]}")
    for honk_goose in casino.gooses_balances_honk:
        print(f"{honk_goose} : {casino.gooses_balances_honk[honk_goose]}")
