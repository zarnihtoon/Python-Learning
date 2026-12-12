#exercise 4
class Student:
    def __init__(self, student_id, name, age, major):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.major = major

    def show_info(self):
        print(f"\n ====== {self.name}'s INFO ===== ")
        print(f" ID   : {self.student_id}")
        print(f" Name : {self.name}")
        print(f" Age  : {self.age}")
        print(f" Major: {self.major}")
        
    

from calculatorforday18 import add, multiply
print(add(10, 5))
print(multiply(20, 8))

from studentforday18 import Student
student1 = Student("101", "ZARNI", 20, "BIS")

student1.show_info()