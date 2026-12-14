'''
Question 5: Hotel Room Booking System
Scenario

A hotel wants to generate the final bill of guests based on the duration of their stay.

Requirements

Create a class named Guest with:

guest_id
guest_name
number_of_days
room_charge_per_day

Initialize the values using a constructor.

Calculations
Room Bill = Number of Days × Room Charge Per Day
GST = 12% of Room Bill
Final Bill = Room Bill + GST
Sample Input
Enter Guest ID : G101
Enter Guest Name : Rohan Mehta
Enter Number of Days : 4
Enter Room Charge Per Day : 2500
Sample Output
------ Hotel Bill ------
Guest ID              : G101
Guest Name            : Rohan Mehta
Number of Days        : 4
Room Charge Per Day   : ₹2500.0
Room Bill             : ₹10000.0
GST (12%)             : ₹1200.0
Final Bill            : ₹11200.0


'''

class Guest:
    def __init__(self):
        self.id=input("Enter your Guest id : ")
        self.name=input("Enter yuor name : ")
        self.days=int(input("Enter days : "))
        self.room_charges=int(input("Enter room chaeges per day : "))
    def display(self):
        self.bill=self.days*self.room_charges
        self.gst=self.bill*0.12
        self.final_bill=self.bill+self.gst
        print(f"""\n
------ Hotel Bill ------
Guest ID              : {self.id}
Guest Name            : {self.name}
Number of Days        : {self.days}
Room Charge Per Day   : {self.room_charges}
Room Bill             :{self.bill}
GST (12%)             : {self.gst}
Final Bill            : {self.final_bill}
""")

g=Guest()
g.display()