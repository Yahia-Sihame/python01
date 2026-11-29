class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def show_stats(self, name: str) -> None:
            print(f"[statistics for {name}]")
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, {self._show_calls} show"
            )

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self._stats: Plant._Stats = Plant._Stats()
        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"Invalid height: {height}cm. Value rejected.")
            return
        self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"Invalid age: {age} days. Value rejected.")
            return
        self._age = age

    def show(self) -> None:
        self._stats.record_show()
        h = round(self._height, 1)
        print(f"{self.name}: {h}cm, {self._age} days old")

    def age(self, age: int = 1) -> None:
        self.set_age(self._age + age)
        self._stats.record_age()

    def grow(self, amount: float = 0.8) -> None:
        self.set_height(self._height + amount)
        self._stats.record_grow()

    def show_extra_stats(self) -> None:
        pass

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show_stats(self, name: str) -> None:
        self._stats.show_stats(name)


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._has_bloomed: bool = False

    def bloom(self) -> None:
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._has_bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter
        self._shade_calls: int = 0

    def produce_shade(self) -> None:
        self._shade_calls += 1
        h = round(self._height, 1)
        d = round(self._trunk_diameter, 1)
        print(
            f"Tree {self.name} now produces a shade of "
            f"{h}cm long and {d}cm wide."
        )

    def show(self) -> None:
        super().show()
        d = round(self._trunk_diameter, 1)
        print(f"Trunk diameter: {d}cm")

    def show_extra_stats(self) -> None:
        print(f"{self._shade_calls} shade")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds: int = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")

    def age(self, age: int = 1) -> None:
        super().age(age)


def statistique(plant: Plant) -> None:
    plant.show_stats(plant.name)
    if plant.__class__.__name__ == "Tree":
        plant.show_extra_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    days = 30
    print(f"is {days} more than a year? -> {Plant.is_older_than_year(days)}")
    days = 400
    print(f"is {days} more than a year? -> {Plant.is_older_than_year(days)}")

    print("=== Flower")
    f1 = Flower("Rose", 15.0, 10, "red")
    f1.show()
    statistique(f1)
    print("[asking the rose to grow and bloom]")
    f1.grow(8.0)
    f1.bloom()
    f1.show()
    statistique(f1)

    print("=== Tree")
    t1 = Tree("Oak", 200.0, 365, 5.0)
    t1.show()
    statistique(t1)
    print("[asking the oak to produce shade]")
    t1.produce_shade()
    statistique(t1)

    print("=== Seed")
    s1 = Seed("Sunflower", 80.0, 45, "yellow")
    s1.show()
    print("[make sunflower grow, age and bloom]")
    s1.grow(90)
    s1.bloom()
    s1.age(20)
    s1.show()
    statistique(s1)

    print("=== Anonymous")
    u1 = Plant.anonymous()
    u1.show()
    statistique(u1)
