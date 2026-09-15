from Patient_Management_Package.patient_module import add_patient, display_patients, search_patient
from Appointment_Management_Package.appointment_module import book_appointment,show_appointment
from Billing_Package.biling_module import generate_bill
from Doctor_Management_Package.doctor_module import add_doctor,display_doctors
doctors=[]
appointment=[]
patients=[]

while True:
    print("""
    Menu:

========== Hospital Management System ==========

1. Add Patient
2. Display Patients
3. Search Patient
4. Add Doctor
5. Display Doctors
6. Book Appointment
7. Show Appointments
8. Generate Bill
9. Exit
""")
    choice=int(input("Enter your choice : "))
    match choice:
        case 1:
            n=int(input("Enter number of patient"))
            for i in range(n):
                patients.append(add_patient())
            print("Patient add Successfully")
        case 2:
            display_patients()
        case 3:
            search_patient()
        case 4:
            n=int(input("Enter number of doctor : "))
            for i in range(n):
                doctors.append(add_doctor())
            print("Doctor info add Successfully")
        case 5:
            display_doctors()
        case 6:
            book_appointment()
        case 7:
            show_appointment()
        case 8:
            print(generate_bill())
        case 9:
            print("Exit")
            break
