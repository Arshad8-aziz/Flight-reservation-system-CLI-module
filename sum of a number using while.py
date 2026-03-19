n = int(input("Enter a number :"))
i = 0
while n :
    i+=n%10
    n//=10
print(i)