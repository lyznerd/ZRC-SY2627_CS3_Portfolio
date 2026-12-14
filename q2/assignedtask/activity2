# ACTIVITY 2: Duck Typing
#
# 1a. What is duck typing?
# Duck typing is a form of polymorphism that does not need inheritance.
# An object can be used if it has the methods or attributes the code needs,
# no matter what its class is. "If it looks like a duck and quacks like a
# duck, it must be a duck."
#
# 1b. What did the Car class need to work in the same loop as Dog and Cat?
# It needed the same method (and any attribute) that the loop uses on
# Dog and Cat. It did not need to inherit from Animal.


# 2. Code
class Car:
    def move(self):
        print("The car drives on the road.")


class Boat:
    def move(self):
        print("The boat sails on water.")


class Drone:
    def move(self):
        print("The drone flies in the sky.")


def start_trip(vehicle):
    vehicle.move()


car = Car()
boat = Boat()
drone = Drone()

start_trip(car)
start_trip(boat)
start_trip(drone)


# 3. How does the code demonstrate polymorphism?
# The same function, start_trip(), calls the same method name, move(),
# but the result depends on the object passed in. Car, Boat, and Drone
# do not share a parent class. They work because each has a move() method,
# which is polymorphism through duck typing.
