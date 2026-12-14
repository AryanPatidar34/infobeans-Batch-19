'''
3. Appointment Management Package

Create a package named "appointment".

Create module:
appointment_module.py


Implement:


a) book_appointment()

Take appointment details:

- Appointment ID
- Patient ID
- Doctor ID
- Appointment Date
- Appointment Time


Store appointment information.


b) show_appointments()

Display all booked appointments.


--------------------------------------------------
'''
appointment=[]
def book_appointment():
    dic={}
    dic["Appointment ID"]=int(input("Enter Appointment id : "))
    dic["Patient ID"]=int(input("Enter Patient id : "))
    dic["Doctor"]=int(input("Enter Doctorid : "))
    dic["Appointment Date"]=input("Enter Appointment date : ")
    dic["Appointment Time"]=input("Enter Appointment time : ")
    appointment.append(dic)
    return dic

def show_appointment():
    for i in appointment:
        for k,v in i.items():
            print(k,":",v)
    



