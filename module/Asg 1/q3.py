'''
Assignment 3 — Date Difference Calculator

Create a program that accepts two dates and displays:

Enter first date: 10-09-2026
Enter second date: 25-12-2026

Display:

Difference in days
Difference in weeks
Difference in hours
Difference in minutes

Example:

Days Difference: 106
Weeks Difference: 15
Hours Difference: 2544
Minutes Difference: 152640
'''

from datetime import datetime
d1=input("Enter first date :")
d2=input("Enter second date :")
date1=datetime.strptime(d1,"%d-%m-%Y")
date2=datetime.strptime(d2,"%d-%m-%Y")
diff=date2-date1
print(diff.days)
print(diff.days//7)
print(diff.total_seconds()/3600)
print(diff.total_seconds()//60)

