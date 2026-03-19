def rev (m) :
    r=0
    while m :
        r = r*10+m%10
        m//=10
    return r
n=int(input("enter a number :"))
print(rev(n))