'''
Assignment 6: Electricity Bill Calculator

An electricity board wants to calculate a customer's electricity bill based on units consumed.

Create a class ElectricityBill with the following attributes:

Consumer number

Consumer name

Units consumed

Rate per unit

Fixed charge

Create the following methods:

calculate_energy_charge() – Calculate units × rate per unit.

calculate_total_bill() – Add energy charge and fixed charge.

display_bill() – Display consumer details and bill amount.

Sample data:

Consumer Number: 501
Consumer Name: Amit
Units Consumed: 250
Rate Per Unit: 6
Fixed Charge: 100

Expected result:

Energy Charge: 1500
Total Bill: 1600
'''


class ElectricityBill():
    def bill_details(self,number,name,units,rate,fix_charges):
        self.number=number
        self.name=name
        self.units=units
        self.rate=rate
        self.fix_charges=fix_charges
    def calculate_energy_charge(self):
        self.unit_charges=self.units*self.rate
    def calculate_total_bill(self):
        self.total=self.unit_charges+self.fix_charges
    def display_bill(self):
        print(f"""\n
Consumer Number:{self.number}
Consumer Name: {self.name}
Units Consumed: {self.units}
Rate Per Unit: {self.rate}
Fixed Charge: {self.fix_charges}
Entry Charge :{self.unit_charges}
Total Bill : {self.total}
 """)
electricitybill=ElectricityBill()
electricitybill.bill_details("501","Amit",250,6,100)
electricitybill.calculate_energy_charge()
electricitybill.calculate_total_bill()
electricitybill.display_bill()