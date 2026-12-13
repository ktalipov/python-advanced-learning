"""An attribute is a named value you access with a dot.

audi.make and boat1.year belong to individual instances. The annotation
year: int describes the expected type but gives year no value.

Since audi has no vehicle_type of its own, it reads Car.vehicle_type.
Changing the class attribute changes what the second print shows.
"""


class Car:
    """Represent a car with a default vehicle type shared by the class."""

    make: str
    model: str
    year: int
    vehicle_type: str = "Passenger vehicle"

class Boat:
    """Represent a boat whose year can be set after creation."""

    year: int

audi = Car()
audi.make = "Audi"
print(audi.vehicle_type)
Car.vehicle_type = "Truck"
print(audi.vehicle_type)

boat1 = Boat()
boat1.year = 2025
print(boat1.year)
