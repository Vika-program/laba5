from src.simulation import simulation

def main() -> None:
    steps = int(input("Введите число шагов: "))
    seed_input = input("Введите seed (или Enter для случайного): ")
    if seed_input == '':
        seed = None
    elif seed_input.isdigit():
        seed = int(seed_input)
    else:
        raise Exception("Неверный тип данных для seed")
    simulation(steps, seed)


if __name__ == "__main__":
    main()
