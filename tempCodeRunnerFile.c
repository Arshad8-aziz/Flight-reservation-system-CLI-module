# a = int(input("enter a number :"))
# b = int(input("enter a number :"))
# if a*b >=1000 :
#     print(a+b)
# else :
#     print(a * b)

# n = int(input("enter a number :"))
# sum = 0
# for i in range (1,n +1,1):
#     sum = sum + i 
#     print(sum)

n = int(input ("enter a number :"))
a = 0 
while n :
    a = a*10+n%10
    n//=10
print(a)

# a = int(input("Enter a value :"))
# r = 0
# while a :
#     r = r*10+a%10
#     a//=10
# print(r)