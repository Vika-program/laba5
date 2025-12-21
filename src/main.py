from src.simulation import simulation

def main() -> None:
    steps_input = input("Введите число шагов: ")
    steps_input = steps_input.strip() # тут была ошибка 5
    if steps_input == '':
        steps = 20
    elif steps_input.isdigit():
        steps = int(steps_input)
    else:
        raise Exception("Неверный тип данных для steps")
    seed_input = input("Введите seed (или Enter для случайного): ")
    seed_input = seed_input.strip()
    if seed_input == '':
        seed = None
    elif seed_input.isdigit():
        seed = int(seed_input)
    else:
        raise Exception("Неверный тип данных для seed")
    simulation(steps, seed)


if __name__ == "__main__":
    main()
