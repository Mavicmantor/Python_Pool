class Plant:
    def __init__(self, name, height, day):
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
    starting_height = 10
    plant = Plant("Rose", starting_height, 9)
    for i in range(8):
        plant.age()
        plant.grow()
        print(f"=== Day {i} ===")
        plant.show()
    print(f"Growth this week: {plant.height - starting_height}cm")


if __name__ == "__main__":
    ft_plant_growth()
