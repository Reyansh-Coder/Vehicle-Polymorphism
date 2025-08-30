# Class 1
class BMW():
    def fuel_type(self):
        print("BMW uses petrol or diesel.")

    def max_speed(self):
        print("BMW's top speed is 250 km/h.")

    def type(self):
        print("BMW is a luxury car.")

# Class 2
class Ferrari():
    def fuel_type(self):
        print("Ferrari uses petrol.")

    def max_speed(self):
        print("Ferrari's top speed is 350 km/h.")

    def type(self):
        print("Ferrari is a sports car.")

# Object Creation
obj_bmw = BMW()
obj_ferrari = Ferrari()

# Common Interface (Polymorphism)
for car in (obj_bmw, obj_ferrari):
    car.fuel_type()
    car.max_speed()
    car.type()
