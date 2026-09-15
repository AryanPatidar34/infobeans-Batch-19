'''
Assignment 10: Personal Expense Calculator

 A person wants to calculate monthly expenses and savings.

Create a class ExpenseTracker with the following attributes:

Person name

Monthly salary

Rent

Food expenses

Travel expenses

Other expenses

Create the following methods:

calculate_total_expenses() – Calculate all expenses.

calculate_savings() – Calculate salary minus total expenses.

display_expense_report() – Display salary, expenses, and savings.

Formula:

Total Expenses = Rent + Food + Travel + Other Expenses
Savings = Monthly Salary - Total Expenses

Sample data:

Monthly Salary: 60000
Rent: 12000
Food: 8000
Travel: 5000
Other Expenses: 3000

Expected result:

Total Expenses: 28000
Savings: 32000
'''

class ExpenseTracker:
    def details(this,name,salary,rent,food_expense,travel_ex,other_ex):
        this.name=name
        this.rent=rent
        this.salary=salary
        this.food_expense=food_expense
        this.travel_ex=travel_ex
        this.other_ex=other_ex
    def calculate_total_ex(self):
        self.total=self.food_expense+self.travel_ex+self.other_ex+self.rent
    def calculate_savings(this):
        this.saving=this.salary-this.total
    def display_expense_report(this):
        print(f"""\n
Monthly Salary:{this.salary}
Rent: {this.rent}
Food: {this.food_expense}
Travel: {this.travel_ex}
Other Expenses: {this.other_ex}

Expected result:

Total Expenses: {this.total}
Savings: {this.saving}
""")
ex=ExpenseTracker()
ex.details("Aryan",60000,12000,8000,5000,3000)
ex.calculate_total_ex()
ex.calculate_savings()
ex.display_expense_report()