'''
============================================================
ASSIGNMENT 3 — VEHICLE RENTAL SYSTEM
====================================


A vehicle rental company rents different types of vehicles.

Create:

Vehicle
|
+-------- Car
|
+-------- Bike

REQUIREMENTS:

1. Create Vehicle class.

Attributes:

* vehicle_number
* brand
* rent_per_day

2. Car should inherit from Vehicle.

Additional:

* number_of_seats

3. Bike should inherit from Vehicle.

Additional:

* engine_cc

4. Initialize parent data using super().

5. Create:

display_vehicle()
calculate_rent(days)

6. Override calculate_rent() in Car and Bike.

7. The child methods must call the parent calculation using super().

8. Use a property for rent_per_day.

9. Create:

@property
@rent_per_day.setter
@rent_per_day.deleter

10. rent_per_day must be greater than 0.

11. Read all information from the user.

INPUT:

Enter Vehicle Number:
Enter Brand:
Enter Rent Per Day:
Enter Vehicle Type:

1. Car
2. Bike

If Car:

Enter Number of Seats:

If Bike:

Enter Engine CC:

Enter Number of Rental Days:

SAMPLE INPUT:

Enter Vehicle Number: MP09AB1234
Enter Brand: Hyundai
Enter Rent Per Day: 1500
Enter Vehicle Type: 1
Enter Number of Seats: 5
Enter Number of Rental Days: 4

EXPECTED OUTPUT:

## Vehicle Details

Vehicle Number: MP09AB1234
Brand: Hyundai
Rent Per Day: 1500
Vehicle Type: Car
Number of Seats: 5

Rental Days: 4
Total Rent: 6000
'''
class vehicle:
    def __int__(self,vehicle_no,brand,rent_per_day):
        self.vehicle_no=vehicle_no
        self.brand=brand
        self.rent_per_day=rent_per_day
    @property
    def rent_per_day(self):
        return rent_per_day
    @rent_per_day.setter
    def rent_per_day(self,rent):
        if rent>0:
            self.rent_per_day=rent
        else:
            print("invalid input")
    @rent_per_day.deleter
    def rent_per_day(self):
        del self.rent_per_day
    def calulate_rent(self,days):
            return days*self.rent_per_day
    def display_vehicle(self):
        print(f"""\n
            vehicle Number :{self.vehicle_no}",
            vehicle brand :{self.brand}
            rent_per_day :{self.rent_per_day}
""")
            
        
class Car(vehicle):
    def __int__(self, vehicle_no, brand, rent_per_day,number_of_seats):
        super().__int__(vehicle_no, brand, rent_per_day)
        self.number_of_seats=number_of_seats
    def display_vehicle(self):
        super().display_vehicle()
        print(f"""\n
        vehicle Number :{self.vehicle_no}",
        vehicle brand :{self.brand}
        rent_per_day :{self.rent_per_day} 
        number_of_seats :{self.number_of_seats}
""")
    def calulate_rent(self,days):
         return super().calculate_rent(days)


class Bike(vehicle):
    def __init__(self,vehicle_no, brand, rent_per_day,engine_cc):
        super().__int__(vehicle_no, brand, rent_per_day)
        self.engine_cc=engine_cc
    def calulate_rent(self,days):
        return super().calculate_rent(days)
    def display_vehicle(self):
        return super().display_vehicle()

vehicle_no=input("Enter vehicle number : ")
brand=input("Enter vehicle brand : ")
rent_per_day=int(input("Enter Rent per day : "))
vehicle_type=input("Enter vehicle type :\n 1.car \n 2.bike\n")
if vehicle_type=="1":
    number_of_seats=int(input("Enter number of seats : "))
    car=Car(vehicle_no,brand,rent_per_day,number_of_seats)
elif vehicle_type=="2":
    engine_cc=int(input("Enter Engine cc : "))
    bike=Bike(vehicle_no,brand,rent_per_day,engine_cc)
else:
    print("invlaid vehicle type ")

days=int(input("Enter number of rental days : "))
print("Vehicle Details : ")
vehicle.display_vehicle()
print("\n Rental Days :",days)
print("Total Rent :",vehicle.calulate_rent(days))