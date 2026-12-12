#Day 19 – External Libraries & pip
#Library means the collections of all Functions and Tools developed by others
import requests

print("Requests Installed Successfully !")

import requests
response = requests.get("https://api.github.com")
print("Status Code: ", response.status_code)

#Getting data from Website/API 
import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
data = response.json()

print("Name: ", data["name"])
print("Email:", data["email"])
print("City: ", data["address"]["city"])

#exercise 3
# Website Status
import requests

response = requests.get("https://api.github.com")
print("Status Code: ", response.status_code)
print("Response Status: ", response.reason)

#exercise 4
#API Data
import requests
url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
data = response.json()

print("Name: ", data["name"])
print("Username: ", data["username"])
print("Email: ", data["email"])
print("City: " , data["address"]["city"])

#exercise 5 - error handling
import requests
try:
    url = "https://jsonplaceholder.typicode.com/users/1"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    print("Name:", data["name"])
    print("Email: ", data["email"])
except requests.exceptions.RequestException as error:
    print("Request Error:", error)