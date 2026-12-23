train_name = "Deccan Queen"
train_number = 22234
ticket_price = 1200.14
is_ac_available = True 
seat_number = [1,2,3,4,5]

# print("Train Name: ",train_name)
# print("Train Number: ",train_number)
# print("Ticket Price: ",ticket_price)
# print("AC Avail: ",is_ac_available)
# print("Seat Number: ",seat_number)

# For loop Practice
# laptops = [{"brand": "HP"},
#            {"brand": "Dell"},
#            {"brand": "Lenovo"},
#            {"brand": "Asus"}]
# for laptop in laptops:
#     print(f"{laptop['brand']}")

# for i in range(0,11):
#     print(i)
    
# for i in range(1,21):
#     if i %2 ==0:
#         print(i)

# for i in range(1,21):
#     if i %2 !=0:
#         print(i)
        
# num = int(input("Enter your Number: "))

# for i in range(1,11):
#     print(num,"X",i,"=",num*i)
    
# total = 0
# for i in range(1,11):
#     total = total + i 
# print("Total: ",total)


# num = 5
# fact = 1
# for i in range(1,num+1):
#     fact = fact*i 
# print("Factorial: ", fact)

# chars = "Python"
# for char in chars:
#     print(char)

# names = ["Jay","Omkar","Dhawal","Miheer","Aryan","Darshan","Bhushan"]

# for name in names:
#     print(name)

# num = [10,30,20,45,200,60,202,756]
# largest_num = num[0]

# for i in num:
#     if i > largest_num:
#         largest_num = i 
# print("The Largest Number is: ", largest_num)

# text = "python programing"
# count = 0

# for char in text:
#     if char in "aeiou":
#         count += 1
# print("Number of vowels: ", count)

# While loop
# i = 1
# while i <= 10:
#     print(i)
#     i+=1

# while i<= 10:
#     total += 1
#     i += 1
# print("Total: ", total)

# num = 1234
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit 
#     num //= 10

# print("Reverse number: ",reverse)

# def welcome():
#     print("Welcome to Professional Course!!")
#     print("Lets Learn Data Science")
# welcome()

# def age_verification():
#     age = int(input("Enter your Age: "))
    
#     if age >= 18:
#         print("Applicable for the License")
#     else:
#         print("Try Again machha")
# age_verification()


# def login(user_name):
#     password=input("Enter your Password: ")
#     while password != "jaysavane":
#         print("Wrong Password!!")
#         password = input("Enter your Password!: ")
    
#     else:
#         print(f"Welcome, {user_name}")
# login("jay")    

# class myclass:
#     total_students = 9
    
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age
    
#     def info(self):
#         print(f"{self.name} is {self.age} years old")
        
# std1=myclass("veena",27)
# std2=myclass("arti",26)
# std3=myclass("jay",25)

# class InvalidAgeError(Exception):
#     pass

# def register_voter(age):
#     if age < 18 :
#         raise InvalidAgeError("Age must be 18 or above to register")
#     print("Voter registered successfully")
# try:
#     register_voter(15)
# except InvalidAgeError as e:
#     print("Registered Failed", e)
    
# class NegativeValueError(Exception):
#     def _init_(self,value,message = "Negative Values are not allowed"):
#         self.value = value
#         self.message = message
#         super().__init__(f"{message}:{value}")
# def square_root(x):
#         if x < 0:
#             raise NegativeValueError(x)
#         return x ** 0.5
# try:
#         result = square_root(-25)
# except NegativeValueError as e:
#         print(f"Error: {e}, Value: {e.value}")
        
# class BankingError(Exception):
#     pass
# class InsufficientFundsError(BankingError):
#     def __init__(self,balance,withdraw_amount):
#         self.balance = balance
#         self.withdraw_amount = withdraw_amount
#         super().__init__(f"Balance: ₹{balance}, Withdrawal: ₹{withdraw_amount}")
# class InvalidAccountError(BankingError):
#     pass
# def withdraw(balance, amount):
#     if balance < amount:
#         raise InsufficientFundsError(balance,amount)
#     print("Withdrawl successful")
# try:
#     withdraw(500,2000)
# except BankingError as e:
#     print("Bank Error:", e)

# import logging
# logging.basicConfig(level=logging.ERROR)

# class FileProssingError(Exception):
#     def __init__(self,filename,msg):
#         self.filename = filename
#         super().__init__(f"{msg} | File: {filename}")
# def process_file(name):
#     try:
#         with open(name,'r') as f:
#             return f.read()
#     except FileNotFoundError as e:
#         logging.error(f"File not Found: {name}")
#         raise FileProssingError(name,"Unable to process file") from e
# try:
#     process_file("data.txt")
# except FileProssingError as e:
#     print("Caught custom exception:", e)
    
# class EcommerceError(Exception): pass
# class PaymentFailedError(EcommerceError): pass
# class OutofStockError(EcommerceError): pass
# class InvalidCouponError(EcommerceError): pass

# def place_order(item,stock,coupon=None):
#     if stock <= 0 :
#         raise OutofStockError(f"{item} is Out of stock")
#     if coupon and coupon != "DISCOUNT50":
#         raise InvalidCouponError(f"Coupon {coupon} is invalid")
#     if not process_payment():
#         raise PaymentFailedError("Payment could not be compleated")
#     print("order placed successfully!")
# def process_payment():
#     import random
#     return random.choice([True, False])
# try:
#     place_order("Laptop",stock=10,coupon="SAVE20")
# except EcommerceError as e:
#     print("Order not placed succesfully", e)
 