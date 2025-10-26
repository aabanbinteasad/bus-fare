# Base class
class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100 

class Bus(Vehicle):
    def fare(self):
       
        total_fare = super().fare()

        total_fare += total_fare * 0.10
        return total_fare

school_bus = Bus("School Volvo", 12, 50)
print(f"Total Bus Fare: Rs {school_bus.fare()}")