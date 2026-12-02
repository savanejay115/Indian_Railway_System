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

def welcome():
    print("Welcome to Professional Course!!")
    print("Lets Learn Data Science")
welcome()

def age_verification():
    age = int(input("Enter your Age: "))
    
    if age >= 18:
        print("Applicable for the License")
    else:
        print("Try Again machha")
age_verification()


def login(user_name):
    password=input("Enter your Password: ")
    while password != "jaysavane":
        print("Wrong Password!!")
        password = input("Enter your Password!: ")
    
    else:
        print(f"Welcome, {user_name}")
login("jay")    