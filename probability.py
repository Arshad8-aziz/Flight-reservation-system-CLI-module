Red = int(input("Enter the no. of red balls :"))
White = int(input("Enter the no. of white balls :"))
Black = int(input("Enter the no. of Black balls :"))
C = int(input("Enter the colour to find probality :"))
total = Red+White+Black
if C==1:
    p = Red/total
elif C==2:
    p = White/total
elif C==3:
    p = Black/total
else:
    print("invalid :")
print("The Probability is :", p)

