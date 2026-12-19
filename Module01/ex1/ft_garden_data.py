class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def ft_garden_data() -> None:
    a = Plant("Rose", 30, 5)
    b = Plant("Sunflower", 80, 45)
    c = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    a.show()
    b.show()
    c.show()


if __name__ == "__main__":
    ft_garden_data()
