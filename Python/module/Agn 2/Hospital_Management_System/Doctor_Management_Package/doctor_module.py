'''
2. Doctor Management Package

Create a package named "doctor".

Create module:
doctor_module.py


Implement the following functions:


a) add_doctor()

Take doctor details:

- Doctor ID
- Doctor Name
- Specialization
- Experience
- Consultation Fees


Store doctor information using list and dictionary.


b) display_doctors()

Display all doctor details.


--------------------------------------------------
'''
doctors=[]
def add_doctor():
    dic={}
    dic["Doctor ID"]=int(input("Enter Dortor id : "))
    dic["Doctor Nmae"]=input("Enter doctor name : ")
    dic["specialization"]=input("Enter doctor specialization : ")
    dic["Experience"]=int(input("Enter experience : "))
    dic["Consulatation Fess"]=int(input("Enter fees : "))
    doctors.append(dic)
    return dic

def display_doctors():
    for i in doctors:
        for k,v in i.items():
            print(k,":",v)
        print()
        