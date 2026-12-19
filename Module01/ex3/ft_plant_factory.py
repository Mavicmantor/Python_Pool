class Plant:
    def __init__(self, name: str, height: float, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day

    def grow(self) -> None:
        self.height = round(self.height * 1.1, 1)

    def age(self) -> None:
        self.day += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.day} days old")


def ft_plant_factory() -> None:
    rose = Plant("Rose", 10.0, 5)
    sunflower = Plant("Sunflower", 23.0, 30)
    cactus = Plant("Cactus", 12.0, 70)
    tulip = Plant("Tulip", 8.0, 7)
    orchid = Plant("Orchid", 16.0, 15)
    lst_of_plants = [rose, sunflower, cactus, tulip, orchid]
    print("=== Plant Factory Output ===")
    for plant in lst_of_plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    ft_plant_factory()
