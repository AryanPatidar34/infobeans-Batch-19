'''
Assignment 1 — Age Calculator

Create a program that accepts the user's date of birth and calculates:

Current age in years
Completed months
Total number of days lived
Next birthday date
Number of days remaining for the next birthday

Input:

Enter DOB (DD-MM-YYYY): 15-08-1998

Expected Output:

Age: 28 years
Total Days Lived: XXXXX days
Next Birthday: 15-08-2027
Days Remaining: XX days


'''
from datetime import datetime,date,timedelta
dob=input("Enter your DOB ")
bdate=datetime.strptime(dob,"%d-%m-%Y")
today=datetime.now()
age=today.year-bdate.year

print("Total Days Lived",(today-bdate).days)
birthday=date(today.year,bdate.month,bdate.day)
if birthday>today.date():
  age-=1
if birthday<=today.date():
  next_birthday=bdate.year+1,bdate.month,bdate.day
else:
  next_birthday = birthday
print("Age :",age)
print("Total Days Lived : ",(today-bdate).days)
print("Next Birthday : ",next_birthday)
print("Days Remaining : ",(next_birthday-today.date()).days)




