# def add(a,b):
#     c = a + b
#     print (c)
# n = int(input("enter a value:"))
# m = int(input("enter a value:"))
# add (n,m)

# def add(a,b):
#     return a + b
# n = int (input ("enter a value:"))
# m = int (input ("enter a value:"))
# a = add(n,m)
# b = add(n,m)
# c = a+b
# print (c)

def rev(a):
    c = 0
    while a :
        c=a%10
        a//=10
        print(c,end="")
        return a
n = int (input ("enter a value:"))
m = int (input ("enter a value:"))
rev(n)
rev(m)
print(n+m)

