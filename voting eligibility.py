Age = int(input("Enter the age :"))
if Age>0 and Age<18 :
    print("Not ELigible to vote")
elif Age>=18 and Age<=75 :
    if Age>=18 and Age<=45 : 
        print("Eligible under group A")
    else:
        print("Eligible under group B")
elif Age>75:
    print("Eligible under group C")
else :
    print ("invalid")               