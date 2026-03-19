def tue(n):
    for i in range (2,n//2+1) :
        if n%i == 0 :  
            return False
    return True
a = int(input("enter a value :"))
for i in range (2,a):
    if tue (i):  
        print(i)