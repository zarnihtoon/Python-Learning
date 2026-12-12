#Day 29 - Python Tesing & Debugging
#What is Testing ?
#Testing means checking the code working properly or not that is excepted!
def calculate_total(price, quantity):
    return price * quantity
result = calculate_total(100,5)
print(result)
#Debugging Means preparing the Errors in the code!
price = 100
quantity = 5

total = price + quantity
print(total)

def calculate_total(price, quantity):
    return price * quantity

assert calculate_total(100, 5) == 500
print("Test Passed!")