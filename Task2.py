class Car:
    def __init__(self, registration_number, maximum_speed, current_speed=0, traveled_distance=0):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = current_speed
        self.traveled_distance = traveled_distance

    def accelerate(self, new_speed):
        self.current_speed= self.current_speed+ new_speed

        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, n_hours):
        self.traveled_distance = self.traveled_distance + self.current_speed * n_hours

#Extend the Car class by adding two subclasses: ElectricCar and GasolineCar.
#Electric cars have the capacity of the battery in kilowatt-hours as their property.
#The initializer of electric cars receives the registration number, maximum speed and battery capacity as its parameter.
#Write initializers for the subclasses. It calls the initializer of the base class to set the first two properties and then sets its capacity.
class ElectricCar(Car):
    def __init__(self, registration_number, maximum_speed, battery_capacity):
        super().__init__(registration_number, maximum_speed)
        self.battery_capacity = battery_capacity

#Gasoline cars have the volume of the tank in liters as their property.
class Gasoline(Car):
    def __init__(self, registration_number, maximum_speed, tank_volume):
        super().__init__(registration_number, maximum_speed)
        self.tank_volume = tank_volume

#Write a main program where you create one electric car(ABC-15, 180km/h, 52.5kWh) and one gasoline car(ACD-123, 165km/h, 32.3l).
e_car= ElectricCar("ABC-15", 180, 52.5)
g_car= Gasoline("ACD-123", 165, 32.3)

#Select speeds for both cars, make them drive for three hours and print out the values of their kilometer counters.
e_car.accelerate(100)
g_car.accelerate(100)

e_car.drive(3)
g_car.drive(3)

print(f"Electric car travel distance: {e_car.traveled_distance}km")
print(f"Gasoline car travel distance: {g_car.traveled_distance}km")