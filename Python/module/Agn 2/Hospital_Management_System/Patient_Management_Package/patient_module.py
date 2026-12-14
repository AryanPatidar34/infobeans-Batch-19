'''
Assignment: Hospital Management System Using Python Packages and Modules

Problem Statement:

Develop a menu-driven Hospital Management System application in Python.

The application should be developed using proper packages and modules.
Do not write the complete program in a single file. Divide the application
into different packages based on functionality.

Project Structure:

HospitalManagement/

    main.py

    patient/
        _init_.py
        patient_module.py

    doctor/
        _init_.py
        doctor_module.py

    appointment/
        _init_.py
        appointment_module.py

    billing/
        _init_.py
        billing_module.py


Requirements:

1. Patient Management Package

Create a package named "patient".

Create module:
patient_module.py


Implement the following functions:

a) add_patient()

Take patient details from user:

- Patient ID
- Patient Name
- Age
- Gender
- Disease
- Mobile Number


Store patient information using list and dictionary.


b) display_patients()

Display all registered patients.


c) search_patient()

Search patient details using Patient ID.
'''
patients=[]
def add_patient():
        dic={}
        dic["id"]=int(input("Enter patient ID :"))
        dic["name"]=input("Enter patient name :")
        dic["age"]=int(input("Enter patient age :"))
        dic["gender"]=input("Enter patient gender :")
        dic["disease"]=input("Enter patient disease :")
        dic["mobile"]=input("Enter mobile number :")
        patients.append(dic)
        return  dic

def display_patients():
    if len(patients)==0:
        print("No patient Registered")
    else:
        for i in patients:
            for k,v in i.items():
               print(k,":",v)
            print()
     
    
def search_patient():
    id=int(input("Enter patient id :"))
    for i in patients:
        if i["id"]==id:
            for k,v in i.items():
                print(k,":",v)
        else:
            print("Enter valid patient id")
        print()
    
    