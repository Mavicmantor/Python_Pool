class Plant:
    def __init__(self, name: str, height: float, day: int) -> None:
        self._name = name
        self._height = 0.0
        self._day = 0
        self.set_height(height)
        self.set_age(day)

    def grow(self) -> None:
        self._height = round(self._height * 1.1, 1)

    def age(self) -> None:
        self._day += 1

    def set_age(self, new_day: int) -> bool:
        if new_day < 0:
            print(f"{self._name}: Error, Age can't be negative.")
            return False
        self._day = new_day
        return True

    def set_height(self, new_height: float) -> bool:
        if new_height < 0:
            print(f"{self._name}: Error, Height can't be negative.")
            return False
        self._height = new_height
        return True

    def get_age(self) -> int:
        return self._day

    def get_height(self) -> float:
        return self._height

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._day} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, day: int, color: str) -> None:
        super().__init__(name, height, day)
        self._color = color
        self._is_bloom = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._is_bloom:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._is_bloom = True


class Tree(Plant):
    def __init__(self, name: str, height: float, day: int, td: float) -> None:
        super().__init__(name, height, day)
        self._trunk_diameter = td

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self.get_height()}cm long and "
              f"{self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self,
                 name: str,
                 ht: float,
                 day: int,
                 hs: str,
                 nv: float
                 ) -> None:
        super().__init__(name, ht, day)
        self._harvest_season = hs
        self._nutritional_value = nv

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.5


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    print("== Flower ==")
    rose = Flower("Rose", 10.0, 7, "pink")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[Make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.age()
        tomato.grow()
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
