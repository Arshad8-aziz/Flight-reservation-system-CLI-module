#printing of a number 
# n = int (input ("Enter a value: "))
# i = 1
# while i<=n :
#     print (i,end = " ")
#     i+=1

# sum of digits of number
# n = int(input ("enter a value :"))
# i = 0
# while n :
#     i+=n%10
#     n//=10
# print(i)

# reversing the number
n = int(input ("enter a value :"))
i = 0
while n :
    i=n%10
    n//=10
    print(i,end = "")
    
# n = int(input("enter a value :"))
# i = 0 ; a = 1
# while n:
#     i = i+n%10*a
#     a*=10
#     n//=10
# print(i)

# Counting the digits of number
# n = int (input ("enter a value :"))
# c = 0
# while n:
#     c+=1
#     n//=10
# print (c)

# factorial of a number 
# n = int (input ("enter a value :"))
# i = 1
# while n :
#     i*=n
#     n+=1
# print (i)



# def split_and_sum(number):
#     num_str = str(number)
#     length = len(num_str)
#     mid = length // 2

#     if length % 2 == 0:
#         part1 = int(num_str[:mid])
#         part2 = int(num_str[mid:])
#     else:
#         part1 = int(num_str[:mid + 1])
#         part2 = int(num_str[mid + 1:])

#     return part1 + part2

# # Example usage:
# num = int(input("Enter a number: "))
# result = split_and_sum(num)
# print("Sum of the two parts:", result)



