class Elevator:
    def __init__(self, bottom,top):
        self.bottom = bottom
        self.top = top
        self.current = bottom

    def floor_up(self):
        self.current += 1

    def floor_down(self):
        self.current -= 1

    def go_to_floor(self, floor):

        if floor in range(self.bottom, self.top + 1):
            if floor > self.current:
                for i in range(self.current, floor):
                    self.floor_up()
                    print(f"you are in floor {self.current}")

            elif floor < self.current:
                for i in range(self.current,floor , -1):
                    self.floor_down()
                    print(f"you are in floor {self.current}")

            elif floor == self.current:
                print("You are on the same floor")

        else:
            print("floor out of range")


class Building:
    def __init__(self, bottom, top, elevators):
        self.bottom = bottom
        self.top = top
        self.elevators = []

        for i in range(elevators):
            self.elevators.append(Elevator(bottom,top))

    def run_elevators(self, number_of_elevator, destination):

        print(f"You are accessing {number_of_elevator} elevator")

        if number_of_elevator <= 0:
            print("number_of_elevator must be greater than 0")

        else:
            if number_of_elevator <= len(self.elevators):
                self.elevators[number_of_elevator-1].go_to_floor(destination)

            elif number_of_elevator > len(self.elevators):
                print("there are no elevators")

    def fire_alarm(self):

        print("\n FIRE ALARM! All elevators are returning to the bottom floor.")

        for i, elevator in enumerate(self.elevators):

            if elevator.current == self.bottom:
                print(f"Elevator {i + 1} is already at the bottom floor.")

            else:
                elevator.go_to_floor(self.bottom)
                print(f"Elevator {i + 1} has reached the bottom floor.")


building = Building(0, 10, 5)

building.run_elevators(1, 5)
building.run_elevators(2, 8)
building.run_elevators(3, 4)

building.fire_alarm()