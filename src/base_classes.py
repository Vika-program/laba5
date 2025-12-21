from src.my_collections import PlayerCollection, CasinoBalance
import random
from termcolor import colored

class Player:
    """Класс игрока"""
    def __init__(self, name, balance) -> None:
        self.name = name
        self.balance = balance


class Goose:
    def __init__(self, name, honk_volume) -> None:
        self.name = name
        self.honk_volume = honk_volume


class WarGoose(Goose):
    def __init__(self, name, honk_volume, power) -> None:
        super().__init__(name, honk_volume)
        self.power = power
    def attack(self, player, damage):
        """
        военный гусь атакует игрока
        :param player: игрок
        :param damage: урон
        :return: None
        """
        print(f"😢 Военный гусь {self.name} {colored('украл', 'red')} у игрока {player.name} {damage}")
        player.balance -= damage

class HonkGoose(Goose):
    def __init__(self, name, honk_volume, panic) -> None:
        super().__init__(name, honk_volume)
        self.panic = panic
    def __call__(self, players, panic_damage):
        """
        Вызываем кричащего гуся для атаки
        :param players: игроки
        :param panic_damage: урон
        :return: None
        """
        for player in players:
            player.balance -= panic_damage


class Chip:
    """Класс фишек"""
    def __init__(self, value) -> None:
        self.value = value
    def __add__(self, other):
        """
        Сложение фишек
        :param other: то, с чем складываем
        :return: новая фишка (объект)
        """
        if isinstance(other, Chip):
            return Chip(self.value + other.value)
        elif isinstance(other, int):
            return Chip(self.value + other)


class Casino:
    def __init__(self) -> None:
        self.players = PlayerCollection()
        self.gooses_war = PlayerCollection()
        self.gooses_honk = PlayerCollection()
        self.players_balances = CasinoBalance()
        self.gooses_balances_war = CasinoBalance()
        self.gooses_balances_honk = CasinoBalance()

    def player_register(self, player):
        self.players.add(player)
        print(f"Зарегистрирован игрок {player.name}")
        print(f'Баланс : {player.balance}')
        self.players_balances.add(player.name, player.balance)

    def goose_war_register(self, goose):
        self.gooses_war.add(goose)
        print(f"Зарегистрирован военный гусь {goose.name}")
        print('Баланс : 0')
        self.gooses_balances_war.add(goose.name, 0)

    def goose_honk_register(self, goose):
        self.gooses_honk.add(goose)
        print(f"Зарегистрирован кричащий гусь {goose.name}")
        print('Баланс : 0')
        self.gooses_balances_honk.add(goose.name, 0)

    def is_enough_money(self, player):
        if player.balance <= 0: # тут была ошибка с неверным знаком
            self.players.remove(player)
            self.players_balances[player.name] = "Игрок проиграл всё"
            print(f"Игрок {player.name} {colored('проиграл ВСЁ', 'red')}")
            return False
        return True

    def win(self):
        """
        Случайный игрок выигрывает
        :return: None
        """
        player = random.choice(self.players)
        chip = Chip(random.randint(5, 30))
        print(f"😄 Игрок {player.name} {colored('выиграл', 'green')} {chip.value}")
        self.players_balances[player.name] += chip.value
        player.balance += chip.value

    def lose(self):
        """
        Случайный игрок проигрывает
        :return: None
        """
        player = random.choice(self.players)
        chip = Chip(random.randint(1, 20))
        print(f"Игрок {player.name} {colored('проиграл', 'red')} {chip.value}")
        self.players_balances[player.name]-= chip.value
        player.balance -= chip.value
        self.is_enough_money(player)

    def honk_goose_attack(self):
        """
        Кричащий гусь наводит панику. Все игроки теряют деньги.
        :return: None
        """
        honk_goose = random.choice(self.gooses_honk)
        panic_damage = random.randint(1, honk_goose.honk_volume * honk_goose.panic)
        honk_goose(self.players, panic_damage)
        print(f"😢 Кричащий гусь {honk_goose.name} навёл панику и под шумок {colored('украл', 'red')} у всех игроков по {panic_damage}")
        self.gooses_balances_honk[honk_goose.name] += panic_damage * len(self.players)
        for player in list(self.players): # тут была ошибка 3
            self.players_balances[player.name] -= panic_damage
            self.is_enough_money(player)

    def war_goose_attack(self):
        """
        Военный гусь крадёт деньги у случайного игрока
        :return: None
        """
        war_goose = random.choice(self.gooses_war)
        player = random.choice(self.players)
        damage = random.randint(1, war_goose.power * war_goose.honk_volume)
        war_goose.attack(player, damage)
        self.gooses_balances_war[war_goose.name] += damage # тут была ошибка с "-" вместо "+"
        self.players_balances[player.name] -= damage # тут была ошибка с "+" вместо "-"
        self.is_enough_money(player)

    def jackpot(self):
        """
        Случайный игрок выигрывает джекпот
        :return: None
        """
        player = random.choice(self.players)
        chip = Chip(random.randint(10, 50)) + Chip(random.randint(10, 50))
        print(f"😄 Игрок {player.name} {colored('выиграл', 'green')} джекпот {chip.value}")
        self.players_balances[player.name] += chip.value
        player.balance += chip.value

    def gooses_union(self):
        """
        Военные гуси объединяются в стаю и вместе грабят игроков
        :return: None
        """
        k = random.randint(1, len(self.gooses_war))
        copy = list(self.gooses_war).copy()
        union = []
        for _ in range(k):
            x = random.choice(copy)
            union.append(x)
            copy.remove(x) #тут была ошибка 4
        print(f"Стая из {k} военных гусей нападает на игроков")
        for goose in union:
            if self.players: # тут была ошибка 6
                player = random.choice(self.players)
                damage = random.randint(1, goose.power * goose.honk_volume)
                goose.attack(player, damage)
                self.gooses_balances_war[goose.name] += damage
                self.players_balances[player.name] -= damage
                self.is_enough_money(player)
            else:
                print('Нет игроков')
                break

    def police(self):
        """
        Часть денег переходят от гусей к игрокам.
        :return: None
        """
        value = round(random.uniform(0.01, 0.05), 2)
        money_war = sum([self.gooses_balances_war[goose] for goose in self.gooses_balances_war])
        money_honk = sum([self.gooses_balances_honk[goose] for goose in self.gooses_balances_honk])
        money_return = int((money_war + money_honk) * value // len(self.players))
        print(f'Полиция призвала гусей к ответственности. У них забрали {int(value * 100)} '
              f'процент(а/ов) от награбленного. Все игроки {colored('получают', 'green')} по {int(money_return)}')
        for goose in self.gooses_balances_war:
            self.gooses_balances_war[goose] = int((1 - value) * self.gooses_balances_war[goose])
        for goose in self.gooses_balances_honk:
            self.gooses_balances_honk[goose] = int((1 - value) * self.gooses_balances_honk[goose])
        for player in self.players:
            player.balance += money_return
            self.players_balances[player.name] += money_return
