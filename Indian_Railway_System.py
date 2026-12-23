#Define Variable for Indian Railway System

train_name = "Rajdhani Express"
train_number = 12301
ticket_price = 2450.50
is_ac_available = True 
seat_numbers = [1,2,3,4,5]

# Showing the Details using print functions

# print("Train Name: " , train_name)
# print("Train Number: " , train_number)
# print("Ticket Price: " , ticket_price)
# print("Ac Availability: " , is_ac_available)
# print("Seat Numbers: " , seat_numbers)

# Show The data types of the variable using the functions

# print("The data type of train_name: ", type(train_name))
# print("The data type of train_number: ", type(train_number))
# print("The data type of ticket_price: ", type(ticket_price))
# print("The data type of is_ac_available: ", type(is_ac_available))
# print("The data type of seat_number: ", type(seat_numbers))

# Getting Passenger Details
# print("-----Indian Railway Booking System-----") 
# name = input("Enter Your Name: ")
# age = int(input("Enter your age: "))
# destination = input("Enter your destination: ")

# # Display booking confirmed
# print("\n=== Booking Details ===")
# print(f"Passenger: {name}")
# print(f"Age: {age}")
# print(f"Destination: {destination}")
# print("Booking Confirmed!")

# # Arthimetic Operators

# base_price = 1500
# service_charge = 100
# total_price = base_price + service_charge

# print(f"Base Price: ₹{base_price}")
# print(f"Service Charge: ₹{service_charge}")
# print(f"Total Price: ₹{total_price}")

# # Comparison operators

# passenger_age = age
# senior_citizen_age = 60
# is_senior = passenger_age >= senior_citizen_age

# print(f"\nis passenger senior citizen {is_senior}")

# Logical operators

# has_ticket = True
# has_id_proof = True
# can_board = has_ticket and has_id_proof

# Control flow - if Statments

# Age based Pricings

# age = int(input("Enter yor age: "))
# if age < 5:
#     price = 0
#     category = "Infant(Free)"
# elif age < 12 :
#     price = 750
#     category = "Child( 50% discount )"
# elif age >= 60:
#     price = 1200
#     category = "Senior Citizen( 12% DIscount )"
# else:
#     price = 1500
#     category = "Adult"
# print(f"Category: {category}")
# print(f"Ticket Price: ₹{price}")

# For Loop - Display available trains

# trains = [
#     {"name": "Rajdhani Express",
#      "number": 12301,
#      "destination":"New Delhi"},
#     {"name": "Shatabi Express",
#      "number": 12001,
#      "destination":"Chennai"},
#     {"name": "Duronto Express",
#      "number": 12291,
#      "destination":"Mumbai"}
# ]
# print("Available Trains")
# for train in trains:
#     print(f"{train['number']} - {train['name']} to {train['destination']}")
    
# while loop - Booking System Menu

# print("\n== Booking Menu ==")
# Choice = 0

# while Choice !=3:
#     print("1. Booking Ticket")
#     print("2.Check Status")
#     print("3.Exit")
#     Choice = int(input("Enter Your Choice: "))
    
#     if Choice == 1:
#         print("Booking ticket.....")
#     elif Choice == 2:
#         print("Checking Status.....")
#     elif Choice == 3:
#         print("Thank you for using Indian railways!")
#     else:
#         print("Invalid Choice")
        
# Trains details using build in function

# train = [
#     {"name": "Rajdhani","Price":2500,"duration":16},
#     {"name": "Shatabdi","Price":1800,"duration":8},
#     {"name": "Duronto","Price":2000,"duration":12},
# ]

# # Map

# train_names = list(map(lambda x:x['name'],train))
# print(f"\nTrain Names: {train_names}")

# # filter
# affordable_trains = list(filter(lambda x:x['Price'] < 2200,train))
# print("Affordable Trains: ",[t["name"] for t in affordable_trains])


# # sorted

# sorted_by_price = sorted(train,key=lambda x:x["Price"])
# print("Sorted by price: ",[t["name"] for t in sorted_by_price])

# class Train:
#     def 
#     def __init__(self,train_number,name,source,destination,total_seats):
        
