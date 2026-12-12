#Day 17 - JSON File Handling
#Need to Import json to use JSON
#example 1
import json
student = { 
    "student_id": "001",
    "name": "ZARNI",
    "age": 20,
    "major": "BIS"
}
with open("student.json","w") as file:
    json.dump(student,file,indent=4)

#Read data from JSON - json.load
import json
with open("student.json","r") as file:
    data = json.load(file)

print(data["name"])
print(data["age"])

#recreate student object from JSON
import json
with open("student.json","r") as file:
    data = json.load(file)

students = []
for item in data:
    student = Student(
        item["student_id"],
        item["name"],
        item["age"],
        item["major"]
    )
    student.append(student)

import json

students = []

# Save Students
def save_students():
    students_data = []

    for student in students:
        student_dict = {
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "major": student.major
        }

        students_data.append(student_dict)

    with open("student.json", "w", encoding="utf-8") as file:
        json.dump(students_data, file, indent=4, ensure_ascii=False)

    print("Students Saved Successfully!")

# Load Students
def load_students():
    try:
        with open("student.json", "r", encoding="utf-8") as file:
            data = json.load(file)

            for item in data:
                student = Student(
                    item["student_id"],
                    item["name"],
                    item["age"],
                    item["major"]
                )

                students.append(student)

            print("Students Loaded Successfully!")

    except FileNotFoundError:
        print("No Previous Data Found!")

    except json.JSONDecodeError:
        print("Invalid JSON File!")