n = int(input("Enter a number :"))
i = 1
while i<n//2 :
    if abs((i//2)**3 - i**2)== n :
        print ("it is a hypher number")
        break
    i+=1
else :
    print ("its not a hypher number")




