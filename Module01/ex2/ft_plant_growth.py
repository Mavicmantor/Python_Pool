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


def ft_plant_growth() -> None:
    starting_height = 10.0
    plant = Plant("Rose", starting_height, 9)
    print("=== Garden Plant Growth ===")
    plant.show()
    for i in range(1, 8):
        plant.age()
        plant.grow()
        print(f"=== Day {i} ===")
        plant.show()
    print(f"Growth this week: {round(plant.height - starting_height, 1)}cm")


if __name__ == "__main__":
    ft_plant_growth()
