#Day 23 - Data Visualization with Python ( Matplotib )
#Bar Chart
import matplotlib.pyplot as plt

names = ["Zarni","Aung Aung", "Su Su","Mg Mg"]
marks = [85,70,92,55]

plt.bar(names, marks)

plt.title("Student Marks")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()

#Line Chart
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
sales = [100, 150, 120, 200, 250]

plt.plot(days, sales, marker="o")

plt.title("Weekly Sales")
plt.xlabel("Days")
plt.ylabel("Sales")

plt.show()

#Pie Chart 
import matplotlib.pyplot as plt
majors = ["BIS","SE", "KE"]
students = [40, 35, 25]

plt.pie( 
    students,
    labels=majors,
    autopct="%1.1f%%"
)
plt.title("Student by Major")
plt.show()

#Chart with Pandas
import pandas as pd
import matplotlib.pyplot as plt
data = { 
    "Name" : ["Zarni", "Aung Aung", "Su Su", "Mg Mg"],
    "Marks" : [85,70,92,55]
}
df = pd.DataFrame(data)
df.plot(
    x="Name",
    y="Marks",
    kind= "bar",
    title= "Student Marks"
)
plt.ylabel("Marks")
plt.show()