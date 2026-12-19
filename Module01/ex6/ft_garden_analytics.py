class Plant:
    class Statistics:
        def __init__(self) -> None:
            self._nbr_of_grow = 0
            self._nbr_of_age = 0
            self._nbr_of_show = 0

        def add_nbr_of_grow(self) -> None:
            self._nbr_of_grow += 1

        def add_nbr_of_age(self) -> None:
            self._nbr_of_age += 1

        def add_nbr_of_show(self) -> None:
            self._nbr_of_show += 1

        def display(self) -> None:
            print(
                f"Number of Age: {self._nbr_of_age} | "
                f"Number of Grow: {self._nbr_of_grow} | "
                f"Number of Show: {self._nbr_of_show}"
            )

    def __init__(self, name: str, height: float, day: int) -> None:
        self._name = name
        self._height = 0.0
        self._day = 0
        self.set_height(height)
        self.set_age(day)
        self.stat = self.Statistics()

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._day} days old")
        self.stat.add_nbr_of_show()

    def grow(self) -> None:
        self._height = round(self._height * 1.1, 1)
        self.stat.add_nbr_of_grow()

    def age(self) -> None:
        self._day += 1
        self.stat.add_nbr_of_age()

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

    @staticmethod
    def older_one_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0,)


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


class Seed(Flower):
    def __init__(self, name: str, height: float, day: int, color: str) -> None:
        super().__init__(name, height, day, color)
        self._seed = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seed}")

    def bloom(self) -> None:
        super().bloom()
        self._seed = 42


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._nbr_of_shade = 0

        def add_nbr_of_shade(self) -> None:
            self._nbr_of_shade += 1

        def display(self) -> None:
            super().display()
            print(f"Number of Shade: {self._nbr_of_shade}")

    stat: Statistics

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
        self.stat.add_nbr_of_shade()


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


def ft_show_statistics(stat: Plant.Statistics) -> None:
    print("= Statistics Of Plant =")
    stat.display()


def ft_garden_analytics() -> None:
    print("=== Plant Method ===")
    print(f"Is 30 days more than a year? -> {Plant.older_one_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.older_one_year(400)}")
    print()
    print("=== Garden Plant Types ===\n")
    print("== Flower ==")
    rose = Flower("Rose", 10.0, 7, "pink")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    ft_show_statistics(rose.stat)
    print("\n== Seed ==")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[Make Sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    print()
    ft_show_statistics(sunflower.stat)
    print()
    print("== Tree ==")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    ft_show_statistics(oak.stat)
    print()
    print("== Vegetable ==")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[Make tomato grow and age for 20 days]")
    for _ in range(0, 20):
        tomato.age()
        tomato.grow()
    tomato.show()
    print()
    ft_show_statistics(tomato.stat)
    print("\n== Unknown Plant ==")
    anonymous = Plant.anonymous()
    anonymous.show()
    print()
    ft_show_statistics(anonymous.stat)


if __name__ == "__main__":
    ft_garden_analytics()
