# Day 15 - OOP Review & Mini Project Upgrade
class Student:
    def __init__(self, student_id, name , age, major):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.major = major

    def show_info(self):
        print(f"\n ----- {self.name.title()}'s INFO ------ ")
        print(f" ID     : {self.student_id}")
        print(f" Name   : {self.name.title()}")
        print(f" Age    : {self.age}")
        print(f" Major  : {self.major.upper()}")

students = []
def add_student():
    try:
        student_id = int(input("Enter Student's ID : "))
        for student in students:
            if student.student_id == student_id:
                print(" This ID Already Exists ! ")
                return 
        name = input("Enter Student's Name : ")
        age = int(input("Enter Student's Age : "))
        major = input("Enter Student's Major : ")

        if age <= 0:
            print(" Invalid Age ! ")
            return 
        student = Student(student_id, name, age, major)
        students.append(student)
    except ValueError:
        print("Enter Age As Number ! ")

def view_students():
    if not students:
        print("Students Not Found ! ")
        return 
    for student in students:
        student.show_info()

def search_students():
    search_id = int(input("Enter Student's ID : "))
    for student in students:
        if student.student_id == search_id:
            print(f"\n ===== {student.name.title()} IS FOUND ! ==== ")
            student.show_info()
            return 
    print("Student Not Found !")

def update_student():
    search_id = int(input("Enter Student's ID : "))

    for student in students:
        if student.student_id == search_id:
            print(f" {student.name.title()} is found ! ")

            try:
                new_name = input("Enter Student's New Name : ")
                new_age = int(input("Enter Student's New Age : "))
                new_major = input("Enter Student's New Major : ")

                if new_age <= 0:
                    print(" Invalid Age ! ")
                    return 
                student.name = new_name
                student.age = new_age
                student.major = new_major
                
                print("Student Updated Successfully ! ")
                return 

            except ValueError:
                print(" Enter Age as a Number ! ")
                return

    print("Student Not Found ! ")

def count_student():
    print("Total Students : ", len(students))

def sort_student():
    if not students:
        print("No Student Found ! ")
        return 
    students.sort(key=lambda student: student.name.lower())
    print("Students Sorted Successfully ! ")

    for student in students:
        print(student.name.title())

def delete_student():
    delete_id = int(input("Enter Student's ID : "))

    for student in students:
        if student.student_id == delete_id:
            students.remove(student)
            print(f"{student.name} Is Removed Successfully ! ")
            return 

    print("Student Not Found ! ")

while True:
    print("\n ===== STUDENT MANAGEMENT SYSTEM ===== ")
    print("  1 . Add Student ")
    print("  2 . View Students ")
    print("  3 . Search Student ")
    print("  4 . Update Student ")
    print("  5 . Delete Student ")
    print("  6 . Count Students ")
    print("  7 . Sort Student By Name ")
    print("  8 . Exit ")

    choice = input("Choose : ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_students()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        count_student()
    elif choice == "7":
        sort_student()
    elif choice == "8":
        print("Thank You ! ")
        break
    else:
        print("Invalid Choice ! wth are you doing !!! ")


        



        