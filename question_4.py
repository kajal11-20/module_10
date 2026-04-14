import random


class Car:
    def __init__(self, reg, max_speed):
        self.reg = reg
        self.max_speed = max_speed
        self.speed = 0
        self.distance = 0

    def accelerate(self, change):
        self.speed += change
        if self.speed < 0:
            self.speed = 0
        if self.speed > self.max_speed:
            self.speed = self.max_speed

    def drive(self, hours):
        self.distance += self.speed * hours


class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            change = random.randint(-10, 15)
            car.accelerate(change)
            car.drive(1)

    def print_status(self):
        print("\n--- Race Status ---")
        print("Car | Speed | Distance")
        for car in self.cars:
            print(car.reg, "|", car.speed, "|", car.distance)

    def race_finished(self):
        for car in self.cars:
            if car.distance >= self.distance:
                return True
        return False


# MAIN PROGRAM
cars = []
for i in range(10):
    cars.append(Car("CAR-" + str(i+1), random.randint(100, 200)))

race = Race("Grand Demolition Derby", 8000, cars)

hours = 0

while not race.race_finished():
    race.hour_passes()
    hours += 1

    if hours % 10 == 0:
        race.print_status()

race.print_status()
print("\nRace finished in", hours, "hours!")