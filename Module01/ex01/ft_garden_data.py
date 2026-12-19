class Plant:
    def __init__(self, name, height, age) -> None:
        self.name = name
        self.height = height
        self.age = age
    def show(self, name, height, age) -> None:
        print(f"{name}: {height}cm, {age} days old")

def ft_garden_data() -> None:
    a = Plant("Rose", 30, 5)
    b = Plant("Sunflower", 80, 45)
    c = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    a.show(a.name, a.height, a.age)
    b.show(b.name, b.height, b.age)
    c.show(c.name, c.height, c.age)


if  __name__ == "__main__":
    ft_garden_data()
