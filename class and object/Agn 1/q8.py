'''

Assignment 7: Mobile Phone Data Usage

A mobile user wants to calculate their remaining internet data.

Create a class MobilePlan with the following attributes:

Customer name

Mobile number

Total data in GB

Used data in GB

Validity in days

Create the following methods:

calculate_remaining_data() – Calculate remaining data.

calculate_usage_percentage() – Calculate the percentage of data used.

display_plan() – Display the plan details and results.

Sample data:

Total Data: 50 GB
Used Data: 18 GB
Validity: 28 days

Expected result:

Remaining Data: 32 GB
Usage Percentage: 36.0%
'''


class MobilePlan:
    def plandetails(self,cust_name,mob_num,total_data,used_data,validity):
        self.cust_name=cust_name
        self.mob_num=mob_num
        self.total_data=total_data
        self.used_data=used_data
        self.validity=validity

    def calculate_remaining_data(self):
        self.remaining=self.total_data-self.used_data
    def calculate_usage_percentage(self):
        self.usage_percentage=self.used_data/self.total_data*100
    def display_plan(self):
        print(f"""\n
Customer Name :{self.cust_name}
Customer Mobile :{self.mob_num}
Total Data:{self.total_data}
Used Data: {self.used_data}
Validity: {self.validity}

Expected result:

Remaining Data: {self.remaining} GB
Usage Percentage: {self.usage_percentage}
""")

mobileplan=MobilePlan()
mobileplan.plandetails("Aryan","7878076387",50,18,28)
mobileplan.calculate_usage_percentage()
mobileplan.calculate_remaining_data()
mobileplan.display_plan()
