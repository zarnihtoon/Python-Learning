#Day 26 - Python Error Handling & Input Validation
while True:
    try:
        age = int(input("Enter Age: "))

        print("Your Age is ", age)

        
    except ValueError:
        print("Please Enter Numbers Only!")

#using a function many times
def get_integer(message):
    while True:
        try:
            number = int(input(message))
        except ValueError:
            print("Please Enter Numbers Only!")

            return number

product_id = get_integer("Enter Product ID: ")
quantity = get_integer("Enter Quantity: ")

#for decimal numbers
def get_float(message):
    while True:
        try:
            number = float(input(message))

            return number
        except ValueError:
            print("Please Enter Valid Numbers!")

price = get_float("Enter Price: ")