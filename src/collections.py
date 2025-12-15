class PlayerCollection:
    def __init__(self, players=None):
        """
        Инициализация коллекции
        :param players: начальный список игроков (необязательно)
        """
        if players is None:
            self.players = []
        else:
            self.players = list(players)

    def __getitem__(self, index):
        """
        Поддержка срезови доступа по индексу
        :param index: Целочисленный индекс или объект slice.
        :return: Игрока по индексу или новый PlayerCollection для среза.
        """
        if isinstance(index, slice):
            return PlayerCollection(self.players[index])
        return self.players[index]

    def __iter__(self):
        """
        Поддержка итерации
        :return: возвращает итератор
        """
        return iter(self.players)

    def add(self, player):
        """
        Добавляет элемент в коллекцию
        :param player: объект Player
        :return: None
        """
        self.players.append(player)

    def __len__(self):
        """
        Ищет длину
        :return: длина коллекции
        """
        return len(self.players)

    def __contains__(self, item):
        """
        Поддержка поиска по объекту или строке в коллекции
        :param item: то, что ищем
        :return: True/False
        """
        if isinstance(item, str):
            return any(p.name == item for p in self.players)
        for player in self.players:
            if player == item:
                return True
        return False

    def remove(self, player):
        """
        Удаляет игрока из коллекции
        :param player: объект Player
        :return: None
        """
        if len(self.players) == 0:
            raise Exception('Игроков пока нет')
        if player not in self.players:
            raise Exception(f'Игрока {player.name} нет')
        self.players.remove(player)


class CasinoBalance:
    def __init__(self, casino_balance=None):
        """
        Инициализация коллекции
        :param casino_balance: начальный словарь балансов
        """
        if casino_balance is None:
            self.casino_balance = {}
        else:
            self.casino_balance = dict(casino_balance)

    def __setitem__(self, player_name, value):
        """
        Устанавливает баланс игрока
        :param player_name: имя игрока, у которого меняем баланс
        :param value: значение
        :return: None
        """
        print(f"💰 Баланс {player_name} : {value}")
        self.casino_balance[player_name] = value

    def __getitem__(self, player_name):
        """
        Получаем баланс игрока
        :param player_name: имя
        :return: баланс
        """
        if player_name not in self.casino_balance:
            raise Exception("Такого игрока нет")
        return self.casino_balance[player_name]

    def __iter__(self):
        """
        Поддержка итерации
        :return: итератор
        """
        return iter(self.casino_balance)

    def add(self, player_name, value):
        """
        Добавление игрока в коллекцию
        :param player_name: имя (ключ)
        :param value: баланс (значение)
        :return:
        """
        self.casino_balance[player_name] = value

    def remove(self, player_name):
        """
        Удаление игрока из коллекции
        :param player_name: имя игрока
        :return: None
        """
        if len(self.casino_balance) == 0:
            raise Exception('Игроков пока нет')
        if player_name not in self.casino_balance:
            raise Exception(f'Игрока {player_name} нет')
        del self.casino_balance[player_name]

    def __len__(self):
        """
        Ишет длину
        :return: длина
        """
        return len(self.casino_balance)
