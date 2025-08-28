class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("The car is driving.")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying.")


vehicles = [
    Car(),
    Plane()
]

print("--- Demonstrating Polymorphism ---")
for vehicle in vehicles:
    vehicle.move()

