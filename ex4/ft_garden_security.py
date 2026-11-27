class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self._height: float = 0.0
        self._age: int = 0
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
        h = round(self._height, 1)
        print(f"{self.name}: {h}cm, {self._age} days old")

    def age(self) -> None:
        self.set_age(self._age + 1)

    def grow(self, amount: float = 0.8) -> None:
        self.set_height(self._height + amount)
