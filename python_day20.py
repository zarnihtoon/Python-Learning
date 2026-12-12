#Day 20 - Pandas Basics
#Pandas : A libray to Analysis Data
import pandas as pd
print("Pandas Installed Successfully!")

#Creating of Data Frame
import pandas as pd 
data = { 
    "Name": ["Zarni", "Aung Aung", "Su Su", "Mg Mg"],
    "Age": [20, 21, 19,22],
    "Major": ["BIS","SE","KE","BIS"],
    "Marks": [85,70,90,65]

}
df = pd.DataFrame(data)
high_marks = df[df["Marks"] >= 80]
print(high_marks)

#Creating of Data Frame
import pandas as pd 
data = { 
    "Name": ["Zarni", "Aung Aung", "Su Su", "Mg Mg"],
    "Age": [20, 21, 19,22],
    "Major": ["BIS","SE","KE","BIS"],
    "Marks": [85,70,90,65]

}
df = pd.DataFrame(data)
high_marks = df[df["Marks"] >= 80]

#print(high_marks)
print(df[["Name","Marks"]])
print("Total:", df["Marks"].sum())

print("Average:",df["Marks"].mean())
print("Highest:", df["Marks"].max())
print("Lowest:",df["Marks"].min())
print("Count:",df["Marks"].count())

#exercise 5
import pandas as pd
df = pd.read_csv("student.csv")
print(df)