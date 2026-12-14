
'''

Assignment 2 – Vehicle Rental System

Create a parent class Vehicle with:

vehicle_no
brand
rent_per_day

Create two child classes:

Car
Bike


Requirements
Take vehicle details and number of rental days from the user.
Use super() to initialize common attributes.
Create a method calculate_rent(days) in the parent class.
Override the method in both child classes.
For a Car, add ₹500 service charge to the rental amount.
For a Bike, add ₹200 service charge.
Display the final rental amount.
Sample Input
Enter Vehicle Number: MP09AB1234
Enter Brand: Honda
Enter Rent Per Day: 800
Enter Number of Days: 3
Enter Vehicle Type: Car
Expected Output
----- Rental Details -----
Vehicle Number : MP09AB1234
Brand          : Honda
Rent Per Day   : 800
Number of Days : 3
Vehicle Type   : Car
Rental Amount  : 2400
Service Charge : 500
Final Amount   : 2900

'''


class Vehicle:
    def __init__(self,vehicle_no,brand,rent_per_day):
        self.vehicle_no = vehicle_no
        self.brand = brand
        self.rent_per_day = rent_per_day

    def calculate_rent(self,days):
        self.days = days
        return days * self.rent_per_day


class Car(Vehicle):
    def __init__(self,vehicle_no,brand,rent_per_day):
        super().__init__(vehicle_no,brand,rent_per_day)

    def calculate_rent(self,days):
        self.days = days
        return days * self.rent_per_day

class Bike(Vehicle):
    def __init__(self,vehicle_no,brand,rent_per_day):
        super().__init__(vehicle_no,brand,rent_per_day)

    def calculate_rent(self,days):
        self.days = days
        return days * self.rent_per_day


vehicle_no = input("Enter Vehicle Number: ")
brand = input("Enter Brand: ")
rent_per_day = int(input("Enter Rent Per Day: "))
days = int(input("Enter Number of Days: "))
vehicle_type = input("Enter Vehicle Type: ")

if vehicle_type == "Bike":
    obj = Bike(vehicle_no,brand,rent_per_day)
    print(f"""
----- Rental Details -----
Vehicle Number : {vehicle_no}
Brand          : {brand}
Rent Per Day   : {rent_per_day}
Number of Days : {days}
Vehicle Type   : {vehicle_type}
Rental Amount  : {obj.calculate_rent(days)}
Service Charge : 200
Final Amount   : {obj.calculate_rent(days) + 200}
""")
elif vehicle_type == "Car":
    obj = Car(vehicle_no,brand,rent_per_day)
    print(f"""
----- Rental Details -----
Vehicle Number : {vehicle_no}
Brand          : {brand}
Rent Per Day   : {rent_per_day}
Number of Days : {days}
Vehicle Type   : {vehicle_type}
Rental Amount  : {obj.calculate_rent(days)}
Service Charge : 500
Final Amount   : {obj.calculate_rent(days) + 500}
""")

