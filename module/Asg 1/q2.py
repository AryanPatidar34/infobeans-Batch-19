'''
2.
 Employee Joining & Experience System

Create an employee experience calculator.

Read:

Employee name
Joining date
Current date

Calculate:

Total days worked
Total years worked
Total months approximately
Experience in Years Months Days
Whether employee has completed 1 year
Whether employee has completed 5 years

Example:

Enter employee name: Rahul
Enter joining date: 10-06-2021
Enter current date: 10-09-2026

Output:

Employee: Rahul
Joining Date: 10-06-2021
Experience: 5 Years 3 Months 0 Days
Total Days Worked: 1918
5 Years Completed: Yes
'''
from calendar import calendar, month
from datetime import date,datetime,timedelta
name=input("Enter name :")
join=input("Enter joining date : ")
cur=datetime.now()
joining=datetime.strptime(join,"%d-%m-%Y")
year=cur.year-joining.year
mon=cur.month-joining.month
day=cur.day-joining.day
print(year,"Years",mon,"Months",day,"Days")
days=(cur-joining).days
print("Total Days worked :",days)
if year==1:
    print("1 Year completed :Yes")
elif year>=5:
    print("5 years completed :Yes")



