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
                print("You are in the same floor")

        else:
            print("floor out of range")


h = Elevator(0,10)

h.go_to_floor(5)
h.go_to_floor(1)
h.go_to_floor(2)
h.go_to_floor(2)