# l=[[int(i)for i in input().split()]]
# print(l)

# n = int(input ("enter the no. of list : "))
# l=[[int(i)for i in input("Enter the list :").split()]for i in range (n)]
# print(l)


# n = int ( input ("Enter the number of rows : "))
# m = int ( input ("Enter the number of columns :"))
# l = [[int(i)for i in input().split()][:m]for i in range(n)]
# for i in range (n):
#     for j in range (m):
#         print (l[i][j],end = " ")
#     print()

# n = int ( input ("Enter the number of rows : "))
# m = int ( input ("Enter the number of columns :"))
# l1 = [[int(i)for i in input().split()][:m]for i in range (n)]
# l2 = [[int(i)for i in input().split()][:m]for i in range (n)]
# a = []
# for i in range (len(l1)):
#     b = []
#     for j in range (len(l2[0])):
#         s = 0
#         for k in range (m):
#             s+=l1[i][k]*l2[k][j]
#         b.append(s)
#     a.append(b)
# print (a)

# n = int ( input ("Enter the number of rows : "))
# m = int ( input ("Enter the number of columns :"))
# l1 = [[int(i)for i in input().split()][:m]for i in range (n)]
# a = []
# for i in range (m):
#     b = []
#     for j in range (n):
#         b.append(l1[j][i])
#     a.append(b)
# print (a)

# t=("Arshad",20, "Python")
# name, age, language=t
# print (name)
# print(age)
# print(language)

# a = {3,4,53,2,5}
# b = a.pop()
# print(a)
# print(b)

# d={}
# d1=set()
# print(type(d))
# print(type(d1))

# d={"name": "arshad", "age":21,"language":"python"}
# for i in d:
#     print(d[i])
# i=name => name
# i=age => age
# i=language => language
# d={"name":"arshad","age":21,"language":"python"}
# for i in range(len(d)):
#     print(i)


# d={input():input()}
# print(d)
# n=int(input())
# d={input("key:"):input("Value:") for i in range(n)}
# print(d)

# len():
# d={"name":"arshad", "age":21, "language":"python"}
# print(len(d))
# pop():remove the data based on th key.
# d={"name":"arshad", "age":21,"language":"python"}
# c=d.pop("language")
# print(d)
# print(c)
# delete(): remove the data based on th key.
# d={"name":"arshad","age":21,"language":"python"}
# del d["age"]
# print(d)r
# update(): used to add collection of data.
# d={"name": "arshad", "age":21, "language": "python"}
# d.update({"Id":101})
# print(d)
# copy():
# d={"name":"arshad","age":21,"language":"python"}
# c=d. copy()
# c.update({"Id":101})
# print(c)
# print(d)
# popitem(): remove the value at the end of the dict
# d={"name":"arshad", "age":21, "language":"python"}
# d.popitem()
# print(d)

# class lap():
#     def dispaly(self):
#         print("ware")
#     def dispaly(self):
#         print("soft")


# hp=lap()
# hp. dispaly()

a = 0
for i in range (1,5):
    if (i%2==0):
        a=a+1
print(a)