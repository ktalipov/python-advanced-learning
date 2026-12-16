"""Create a Vehicle class that tracks how many vehicles have been created.

Description:
    Define a Vehicle class with three instance attributes: brand, model, and year.
    Add a class attribute called total_vehicles and initialize it to zero.
    Increment it each time a new Vehicle instance is created.

Input:
    Set the brand, model, and year for several vehicles directly in the code.

Output:
    After creating each vehicle, print its brand, model, and year along with
    the total number of vehicles created so far.

Constraints:
    Use only basic Python features to define the class and work with class
    attributes.

Examples:
    Input: brand="Toyota", model="Camry", year=2020
    Output: Toyota Camry (2020), total vehicles: 1

    Input: brand="BMW", model="X5", year=2019
    Output: BMW X5 (2019), total vehicles: 2
"""

# Solution


class Vehicle:
    total_vehicles = 0

    def __init__(self, brand: str, model: str, year: int) -> None:
        self.brand = brand
        self.model = model
        self.year = year
        Vehicle.total_vehicles += 1

    @classmethod
    def get_total_vehicle(cls) -> int:
        return cls.total_vehicles

    def __str__(self) -> str:
        return f"{self.brand} {self.model} ({self.year})"


car1 = Vehicle("Toyota", "Camry", 2020)
print(f"{car1}, total vehicles: {Vehicle.get_total_vehicle()}")

car2 = Vehicle("BMW", "X5", 2019)
print(f"{car2}, total vehicles: {Vehicle.get_total_vehicle()}")
