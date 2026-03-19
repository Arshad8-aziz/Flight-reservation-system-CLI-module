# pr = print
# none = not pr(pr("hai",end=" ") if not None else "hello",end = ",")
# pr("TEQ" if none else "T4TEQ")

# for i in range (False,True+3) :
#     print(i,end=' ')

# s = 0 ; i = 1
# while i<=10 :
#     if i%3==0 and i%5==0:
#         s+=int(i**0.5)
#     elif i%2 == 0:
#         s+=(i**2)
#     i+=1
# print(int(s**0.5))

# k=0
# for i in range (5,10):
#     for j in range (1,5):
#         if i%j==0:
#             k+=j
# print(k)

# true,false=False,True
# print('Python' and False is not false and true is False or 'python')

# print(print("hai"))

# n,m,x = 10,4,0
# x+=n//m
# for i in range (m) :
    # print (i+x,end =' ')

# for i in range (10 - 9,(4**2)-(2*3),(2+1)):
#     if i == 5 :
#         break
#     else :
#         print(i,end=' ')
# else :
#     print("T4TEQ")

# for i in range(3):
#     print(i)
#     if i == 5:
#         break
# else:
#     print("Loop finished without break")

# r = int(input(' '))
# w = int(input(" "))
# b = int(input(" "))
# c = int(input(" "))
# t = r+w+b
# if c == 1 :
#     print("p=",r/t)
# if c == 2 :
#     print("p=",w/t)
# if c == 3 :
#     print("p=",b/t)

# t = int(input())
# h = int(input())
# if t>=30 and h>=90:
#     print("h and h ")
# if t>=30 and h<90:
#     print("h")
# if t<30 and h>=90:
#     print("c and h ")
# if t<30 and h<90:
#     print("c ")

# a = int(input())
# b = 0
# for i in range (a) :
#     if i%3==0 and i%5==0:
#         b+=i
# print(b)

# n = int(input ())
# for i in range (int(n//2)):
#     if abs((i//2)**3 - (i**2))== n :
#         print("hyper")
#         break
# else :
#     print ("not hyper")

# def num (n):
#     return n if n<=1 else n + num(n-1)
# r = num (4)
# print(r)

# def perfect(n):
    # a = 0
    # for j in range (n):
        # for i in range (1,n+1):
            # if n % i == 0 :     
                # a=i
                # print (a,end=' ') 
#     if a == n :
#         print('perfect')
#     else:
#         print('not perfect')
# b = int(input('Enter a value :'))
# perfect(12)

# def prime(a):
#     for i in range (2,a):
#         if a%i==0 :
#             return False
#             break
#     else :
#         return True 
            
# n = int(input("Enter a value :"))
# if prime(n) :
#     print ( "prime")
# else :
#     print( " not prime ")

# def prime(a):
#     for i in range (2,a):
#         if a%i==0 :
#             return False
#             break
#     else :
#         return True 
            
# n = int(input("Enter a value :"))
# for i in range (1,n):
#     if prime(i):
#         print(i)  

# def perfect (a):
#     s = 0
#     for i in range (1,a):
#         if a % i == 0:
#             s+=i
#     return s 

# n = int(input ("Enter a value : "))
# for i in range (1,n+1):
#     if perfect(i)==i:
#         print(i,end = " ")

# a = input ()
# print(a == a[ ::-1] and 'palindrome' or 'not palindrome')

a = 3,2,4
print(type(a))