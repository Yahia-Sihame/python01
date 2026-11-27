class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.plant_age: int = age

    def show(self) -> None:
        h = round(self.height, 1)
        print(f"{self.name}: {h}cm, {self.plant_age} days old")

    def age(self, age: int = 1) -> None:
        self.plant_age += age

    def grow(self, amount: float = 0.8) -> None:
        self.height += amount


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    start_height = rose.height
    rose.show()

    for i in range(1, 8):
        rose.grow()
        rose.age()
        print(f"=== Day {i} ===")
        rose.show()

    end_height = rose.height - start_height
    print(f"Growth this week: {round(end_height, 1)}cm")
