# a = int(input ("enter a value :"))
# if a == 0 :
#     print ("zero")
# elif a > 0 :
#     print("positive")
# else :
#     print ("negative")

age = int (input ("enter your age:"))
loan = int (input ("enter the required loan:"))
salary = int (input("enter your salary :"))
if age >= 25 and 50000>= loan >= 70000 and salary >= 10000:
    print("Eligible")
elif age >=25 and 70000>= loan >= 100000 and salary >= 20000:
    print ("Eligilble")
else :
    print ("not eligible")   
    