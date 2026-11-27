class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.plant_age: int = age

    def show(self) -> None:
        h = round(self.height, 1)
        print(f"{self.name}: {h}cm, {self.plant_age} days old")

    def age(self) -> None:
        self.plant_age += 1

    def grow(self, amount: float = 0.8) -> None:
        self.height += amount


if __name__ == "__main__":
    print("=== Plant Factory Output ===")

    rose = Plant("Rose", 25.0, 30)
    print("Created: ", end="")
    rose.show()

    oak = Plant("Oak", 200.0, 365)
    print("Created: ", end="")
    oak.show()

    cactus = Plant("Cactus", 5.0, 90)
    print("Created: ", end="")
    cactus.show()

    sunflower = Plant("Sunflower", 80.0, 45)
    print("Created: ", end="")
    sunflower.show()

    fern = Plant("Fern", 15.0, 120)
    print("Created: ", end="")
    fern.show()

