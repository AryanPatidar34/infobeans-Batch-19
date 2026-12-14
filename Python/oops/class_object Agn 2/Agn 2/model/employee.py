class employees:
  def __init__(self,employee_id,name,salary,department):
    self.employee_id=employee_id
    self.name=name
    self.salary=salary
    self.department=department

  def display(list):
    print("\nAll Employees:")

    for emp in list:
       print(emp.employee_id,emp.name,emp.salary,emp.department)


  def salary_40000(list):
    print("\nEmployees with salary greater than 40000:")

    for emp in list:
        if emp.salary > 40000:
            print(emp.employee_id,emp.name,emp.salary,emp.department)


  def ITdepartment(list):
        print("\nEmployees from IT Department:")

        for emp in list:
           if emp.department.upper() == "IT":
               print(emp.employee_id,emp.name,emp.salary,emp.department)
  def highest_salary(list):
        highest = list[0]
 
        for emp in list:
            if emp.salary > highest.salary:
                highest = emp

        print("\nHighest Salary Employee:")
        print(highest.employee_id,highest.name,highest.salary,highest.department)


  def Average(list):
     sum=0
     for i in list:
        sum+=i.salary
     print("Averge Marks :",sum/len(list))