n = int (input("enter a value: "))
for i in range (n):
    print("*")

# for i in range (1,n+1):
#      print("*",end = " ")

# for j in range (1,n+1):
#     for i in range (1,n+1):
#         print("*",end = " ")
#     print()

#or
# for i in range (1,n+1):
#     print("*"*n)

# for j in range (1,n+1):
#     for i in range (1,j+1):
#         print("*",end = " ")
#     print()

#or
# for i in range (1,n+1):
#     print(" *"*i)

#21.04.25

# for i in range(1,n+1):
#     for j in range(i,n+1):
#         print('*',end=' ')
#     print()
# or
# for i in range(1,n+1):
#     print('* '*(n-i+1))

# for i in range(1,n+1):
#     for j in range(i,n):
#         print(' ',end=' ')
#     for j in range(1,i+1):
#         print('*',end=' ')
#     print()
# or
# for i in range(1,n+1): 
#     print('  '(n-i)+' '*i)

# for i in range(1,n+1):
#     for j in range(1,i):
#         print(' ',end=' ') 
#     for j in range(i,n+1):
#         print('*',end=' ')
#     print()
# or
# for i in range(1,n+1): 
#     print('  '(i-1)+' '*(n-i+1))

# s=1
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(s,end=' ')
#         s+=1
#     print()

# s=1
# for i in range(1,n+1):
#     for j in range(i,n):
#         print(' ',end='')
#     for j in range(1,i+1):
#         print(s,end=' ')
#         s+=1
#     print()

# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==j or i+j==n+1:
#             print(i,end=' ')
#         else:
#             print(' ',end=' ')
#     print()

