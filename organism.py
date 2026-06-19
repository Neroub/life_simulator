class Organism:
    def __init__(self, name: str, energy: float):
        self.name = name
        self.energy = energy

    def eat(self, food_energy: float):
        self.energy += food_energy
        print(f"{self.name} поел и получил {food_energy} энергии.")

    def is_alive(self) -> bool:
        return self.energy > 0


class Plant(Organism):
    def photosynthesis(self):
        self.energy += 5
        print(f"Растение фотосинтезировало и получило 5 энергии")


class Herbivore(Organism):
    def eat_plant(self, plant: Plant):
        if plant.is_alive():
            self.energy += plant.energy
            print(f"{self.name} съел {plant.name} и получил {plant.energy} энергии")
            plant.energy = 0


class Predator(Organism):
    def eat_herbivore(self, herbivore: Herbivore):
        if herbivore.is_alive():
            self.energy += herbivore.energy
            print(f"{self.name} съел {herbivore.name} и получил {herbivore.energy} энергии")
            herbivore.energy = 0
