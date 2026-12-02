class Car:
    def __init__(self, v1, v2):
        self.registration_number = v1
        self.maximum_speed = v2
        self.current_speed = 0
        self.travelled_distance = 0

car1=Car("ABC-123",142)

print(f"Registration number of the car: {car1.registration_number}")
print(f"Maximum speed of the car: {car1.maximum_speed}")
print(f"Current speed of the car: {car1.current_speed}")
print(f"Total travelled distance of the car: {car1.travelled_distance}")