'''
ssignment 4: Rectangle Calculator

 A civil engineer wants to calculate the area and perimeter of a rectangular plot.

Create a class Rectangle with the following attributes:

Length

Breadth

Create the following methods:

calculate_area() – Calculate the area.

calculate_perimeter() – Calculate the perimeter.

display_result() – Display length, breadth, area, and perimeter.

Formulas:

Area = Length × Breadth
Perimeter = 2 × (Length + Breadth)

Sample data:

Length: 15
Breadth: 8
'''


class Rectangle():
    def detail(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def calculate_area(self):
        self.area=self.length*self.breadth
    def calculate_perimeter(self):
        self.perimeter=2*(self.length+self.breadth)
    def display_result(self):
        print(f"""\n
Length :{self.length}
Breadth :{self.breadth}
Area :{self.area}
Perimeter :{self.perimeter}
""")

rectangle=Rectangle()
rectangle.detail(15,8)
rectangle.calculate_area()
rectangle.calculate_perimeter()
rectangle.display_result()