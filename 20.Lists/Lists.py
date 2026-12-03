# #1
# a=[1,2,3,4,5]
# print(a[0])
# print(a[-1])

# #2
# a=["fist","second","third","fourth","fifth"]
# a[1]="two"
# print(a)

# #3
# a=[1,2,3,4,5]
# for i in range(len(a)):
#     print(a[i])

# #4
# a=[1,2,3,4,5]
# a.append("one")
# a.insert(0,"twoo")
# a.extend("six")

# #5
# a=[1,2,3,4,5]
# a.remove(3)
# a.pop(1)
# print(a)

# #6
# a=[1,2,3,4,5,"z"]
# if "z" in a:
#     print("z in a yess")

# #7
# a=[1,2,3,4]
# z=len(a)

# #8
# a=["one","two","three","four","five"]
# z=a[0:4]
# print(z)

# #9
# a=[1,2,3,4,5]
# z=a[::2]

# #10
# a=[1,2,3,4]
# print(a[::-1])

# #11
# a=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]
# print(a[1][1])

# #12
# a=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]
# for i in range(len(a)):
#     for j in range(a[i]):
#         print(a[i][j],end=" ")

# #13
# a=[[1,2],
#    [3,4]]
# count=0
# for i in range(len(a)):
#     for j in range(len(a[i])):
#         count=count+a[i][j]
# print(count)

#14
a=[[1,2],
    [3,4]]
z=[[1,2],
   [3,4]]
result=[[]]
for i in range(len(a)):
    for j in range(len(z)):
        result = a[i][j] + z[i][j]
print(result)