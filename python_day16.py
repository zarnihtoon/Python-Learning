#Day 16 - File Handling 
class Student:
    def __init__(self, student_id, name, age, major):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.major = major

    def show_info(self):
        print(f"\n===== {self.name.title()}'s INFO =====")
        print("Student ID:", self.student_id)
        print("Name:", self.name.title())
        print("Age:", self.age)
        print("Major:", self.major.upper())

students = []

# Save Data
def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            data = (
                f"{student.student_id},"
                f"{student.name.title()},"
                f"{student.age},"
                f"{student.major.upper()}\n"
            )
            file.write(data)

# Load Data
def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")

                student_id = data[0]
                name = data[1]
                age = int(data[2])
                major = data[3]

                student = Student(
                    student_id,
                    name,
                    age,
                    major
                )

                students.append(student)

    except FileNotFoundError:
        print("No Previous Data Found!")

# Add Student
def add_students():
    try:
        student_id = input("Enter Student ID: ")

        for student in students:
            if student.student_id == student_id:
                print("This ID Already Exists!")
                return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        major = input("Enter Major: ")

        if age <= 0:
            print("Invalid Age!")
            return

        student = Student(student_id, name, age, major)
        students.append(student)

        save_students()

        print("Student Added Successfully!")

    except ValueError:
        print("Please Enter Age as a Number!")

# View Students
def view_students():
    if not students:
        print("No Students Found!")
        return

    for student in students:
        student.show_info()

# Search Student
def search_students():
    search_id = input("Enter Student ID: ")

    for student in students:
        if student.student_id == search_id:
            print("Student Found!")
            student.show_info()
            return

    print("Student Not Found!")

# Update Student
def update_student():
    search_id = input("Enter Student ID: ")

    for student in students:
        if student.student_id == search_id:
            try:
                new_student_id = int(input("Enter New ID: "))
                new_name = input("Enter New Name: ")
                new_age = int(input("Enter New Age: "))
                new_major = input("Enter New Major: ")

                if new_age <= 0:
                    print("Invalid Age!")
                    return
                student.student_id = new_student_id
                student.name = new_name
                student.age = new_age
                student.major = new_major

                save_students()

                print("Student Updated Successfully!")
                return

            except ValueError:
                print("Please Enter Age as a Number!")
                return

    print("Student Not Found!")

# Delete Student
def delete_student():
    delete_id = input("Enter Student ID: ")

    for student in students:
        if student.student_id == delete_id:
            students.remove(student)

            save_students()

            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")

# Count Students
def count_students():
    print("Total Students:", len(students))

# Sort Students
def sort_students():
    if not students:
        print("No Students Found!")
        return

    students.sort(key=lambda student: student.name.lower())

    save_students()
    print("Students Sorted Successfully!")

    for student in students:
        print(student.name)

# Load Data Before Menu Starts
load_students()

# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Count Students")
    print("7. Sort Students by Name")
    print("8. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_students()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_students()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        count_students()

    elif choice == "7":
        sort_students()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Option!")