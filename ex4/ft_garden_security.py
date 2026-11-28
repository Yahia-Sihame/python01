class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self.set_height(height, True)
        self.set_age(age, True)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float, first_time: bool = False) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            if not first_time:
                print("Height update rejected")
            return
        self._height = height
        if not first_time:
            print(f"Height updated: {self._height}cm")

    def set_age(self, age: int, first_time: bool = False) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            if not first_time:
                print("Age update rejected")
            return
        self._age = age
        if not first_time:
            print(f"Age updated: {self._age} days")

    def show(self) -> None:
        h = round(self._height, 1)
        print(f"{self.name}: {h}cm, {self._age} days old")

    def age(self) -> None:
        self.set_age(self._age + 1)

    def grow(self, amount: float = 0.8) -> None:
        self.set_height(self._height + amount)


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()

    print()
    rose.set_height(25.0)
    rose.set_age(30)

    print()
    rose.set_height(-5.0)
    rose.set_age(-10)

    print()
    print("Current state: ", end="")
    rose.show()
