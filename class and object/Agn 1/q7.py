'''
Assignment 8: Car Mileage Calculator

 A car owner wants to calculate the mileage and fuel cost of a journey.

Create a class Car with the following attributes:

Car brand

Car model

Distance travelled in km

Fuel consumed in litres

Petrol price per litre

Create the following methods:

calculate_mileage() – Calculate kilometres per litre.

calculate_fuel_cost() – Calculate total fuel cost.

display_trip_details() – Display car and journey details.

Formulas:

Mileage = Distance / Fuel Consumed
Fuel Cost = Fuel Consumed × Petrol Price

Sample data:

Car Brand: Maruti
Car Model: Swift
Distance: 320 km
Fuel Consumed: 20 litres
Petrol Price: 105
'''

class Car:
    def cardetails(self,brand,model,distance,fuel_consume,petrol_price):
        self.brand=brand
        self.model=model
        self.distance=distance
        self.fuel_consume=fuel_consume
        self.petrol_price=petrol_price
    def calculate_mileage(self):
        self.mileage=self.distance/self.fuel_consume
    def calculate_fuel_cost(self):
        self.fuel_cost=self.fuel_consume*self.petrol_price
    def trip_display(self):
        print(f"""\n
Car Brand:{self.brand}
Car Model:{self.model}
Distance: {self.distance}
Fuel Consumed: {self.fuel_consume}
Petrol Price: {self.petrol_price}

journey details:
Car Mileage : {self.mileage}
Fuel Cost : {self.fuel_cost}
""")

car=Car()
car.cardetails("Maruti","Swift",320,20,105)
car.calculate_mileage()
car.calculate_fuel_cost()
car.trip_display()