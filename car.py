class Car:
    def __init__(self, brand, model, fuel_capacity):
        self.brand = brand
        self.model = model
        self.fuel_capacity = fuel_capacity
        self.fuel = 0
        self.odometer = 0

    def refuel(self, liters):
        free_space = self.fuel_capacity - self.fuel
        if liters <= free_space:
            self.fuel += liters
            return "Artıq qalmadı"
        self.fuel = self.fuel_capacity
        extra = liters - free_space
        return f"{extra} litr artıq qaldı"

    def drive(self, km):
        needed = km * 8 / 100
        if needed <= self.fuel:
            self.fuel -= needed
            self.odometer += km
        else:
            possible_km = self.fuel / 8 * 100
            self.odometer += possible_km
            self.fuel = 0
            print(f"Yanacaq bitdi, {possible_km} km gedildi")

    def info(self):
        print(f"Marka: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Yanacaq: {self.fuel} litr")
        print(f"Yürüş: {self.odometer} km")


car = Car("Toyota", "Corolla", 40)
print(car.refuel(45))
car.drive(100)
car.info()

car2 = Car("BMW", "X5", 3)
car2.refuel(3)
car2.drive(100)
