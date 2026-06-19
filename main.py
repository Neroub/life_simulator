from ecosystem import Ecosystem
from organism import *


def main():
    eco = Ecosystem()
    rabbit = Herbivore("Заяц", 20)
    fox = Predator("Лиса", 30)

    eco.add_organism(rabbit)
    eco.add_organism(fox)

    eco.simulate_day()
    fox.eat_herbivore(rabbit)
    eco.simulate_day()
    eco.kill_all()


if __name__ == "__main__":
    main()
