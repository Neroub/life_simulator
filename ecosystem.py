class Ecosystem:
    def __init__(self, name="eco"):
        self.name = name
        self.organisms = []

    def add_organism(self, organism):
        self.organisms.append(organism)

    def simulate_day(self):
        for org in self.organisms:
            if org.is_alive():
                org.eat(10)
                org.energy -= 15
            else:
                print(f"{org.name} мёртв.")

    def remove_organism(self, organism):
        self.organisms.remove(organism)
        print(f"{organism.name} удалён из экосистемы {self.name}")

    def kill_all(self):
        for org in self.organisms:
            if org.is_alive():
                org.energy = 0
            else:
                print(f"{org.name} уже мёртв.")
