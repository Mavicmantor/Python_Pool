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


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 42)
    print("Plant created: ", end="")
    rose.show()
    print()
    if rose.set_height(25.0):
        print(f"Height updated: {rose.get_height()}cm")
    if rose.set_age(30):
        print(f"Age updated: {rose.get_age()} days")
    print()
    if rose.set_height(-10.0):
        print(f"Height updated: {rose.get_height()}cm")
    else:
        print("Height update rejected")
    if rose.set_age(-5):
        print(f"Age updated: {rose.get_age()} days")
    else:
        print("Age update rejected")
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
