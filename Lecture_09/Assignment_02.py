class Car:
    def __init__(self,registration_number,maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self,acceleration):
        self.current_speed += acceleration
        if self.current_speed >= self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed <= 0:
            self.current_speed = 0

    def drive(self,hours):
        self.travelled_distance +=self.current_speed * hours

class ElectricCar(Car):
    def __init__(self,registration_number,maximum_speed,battery_capacity):
        self.battery_capacity = battery_capacity
        super().__init__(registration_number,maximum_speed)


class GasolineCar(Car):
    def __init__(self,registration_number,maximum_speed,tank_capacity):
        self.tank_capacity = tank_capacity
        super().__init__(registration_number,maximum_speed)


electric1 = ElectricCar("ABC-15", 180, 52.5)
gasoline1 = GasolineCar("ACD-123", 165, 32.3)

print(electric1.registration_number)
print(electric1.maximum_speed)
print(electric1.battery_capacity)

print(gasoline1.registration_number)
print(gasoline1.maximum_speed)
print(gasoline1.tank_capacity)

electric1.accelerate(120)
gasoline1.accelerate(100)

electric1.drive(3)
gasoline1.drive(3)


print("Electric car travelled:", electric1.travelled_distance, "km")
print("Gasoline car travelled:", gasoline1.travelled_distance, "km")