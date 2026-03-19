# a = int (input ("Enter a number :"))
# if a % 2 == 0 :
#     print ("The number is even")
# else :
#     print("The number is odd")

# a = input("Enter the song name :")
# g = input("Enter the artist name :")
# i = f"{a.title()} is a song by {g.title()}"
# print(i)

# location = input ("Enter the location :")
# changed = input ("Enter the changed location :")
# fixed_location = location.replace(location,changed)
# print (fixed_location)

# Rapido = "Your ride is here and the otp id : 3359.Please do not share it with anyone"
# id = Rapido.split(":")[1].split(".")[0].strip()
# print(id)

# Rapido = "Your ride is here and the otp id 3359 please do not share it with anyone"
# id = Rapido.split("id ")[1].split(" please")[0].strip()
# print(id)

# Rapido = "Your ride is here and the otp id : 3359.Please do not share it with anyone"
# position = Rapido.find("otp")
# print(position)

# first_name = input("Enter your first name :")
# last_name = input("Enter your last name :")
# inin = first_name[0].upper()+" "+last_name[0].upper()
# # initial = "".join([word[0].upper() for word in name.split()])
# print(inin)

# word = "the trip ws amazing and the car was clean"
# b = len(word.split())
# print(b)

# items=[]
# while True :
#     item = input("add items(type done if youre finished) :")
#     if item.lower()=="done":
#         break
#     items.append(item)

# print("items in your cart is:",items)

# hello = "Hi this is arshad from theni tamilnadu india"
# task = hello.isspace()
# print(task)   

# a = input ("enter a value :") 
# b = print(f"my name is {a} im from theni")

# def add (*args):
#     total = 0
#     for i in args:
#         total+=i
#     return total

# a = (input("enter a value :"))
# a = [int(i)for i in a.split()]
# result = add(*a)
# print (f"{result} is the final value")


# items = []
# while True :
#     i = input ("Enter your items , (type done if youre done ):")
#     if i.lower() == "done": 
#             break
#     items.append(i)

# print("items in your cart is:",items)
            
# def add (a , b) :
    # return a + b

# total = add(2,4)
# print (total)

# def add (*args) :
#     total=0
#     for i in args :
#         total += i
#     return total

# print(add(2,4,))

# def create_profile (**kwargs) :
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")

# a = input("Enter your name :")
# b = int(input("Enter your age :"))
# c = input("Enter your job : ")
# create_profile(f"name={a},age={b},job={c}")


# test = input("Enter a string :")
# sym = len(test)//2
# a = test[:sym]
# b = test[sym:]

# if a == b:
#     print (" its symmetrical")
# else :
#     print ("not symmetrical")


# def symmetric (test):
#     sym = len(test)//2
#     a = test[:sym]
#     b = test[sym:]
#     if a==b :
#         return("its symmetrical")
#     else :
#         return("not")

# def palindrome (a) :
#     b = a[::-1]
#     if a == b :
#         return("its a palindrome")
#     else :
#         return("its not")
    

# char = input("Enter a string :")
# if symmetric(char) =="its symmetrical" and palindrome(char)=="its a palindrome" :
#     print ("its both symmetric and palindrome ")


# def is_symmetric ( char ) :
#     if len(char)%2!=0 :
#         return False
#     else :
#         midpoint = len(char)//2
#         return(char[:midpoint]==char[midpoint:])
    
# def is_palindrome ( char ):
#     return char == char[::-1] 

# text = input ( " Enter a string : ").lower().strip()
# if is_symmetric (text) and is_palindrome(text) :
#     print("its both symmetric and palindrome")
# elif is_symmetric (text) :
#     print("its symmetrical but not a palindrome")
# elif is_palindrome (text) :
#     print("its palindrome not symmetric")
# else :
#     print("its neither symmetric nor palindrome")

a = input("Enter a string :")
b = a.split()


