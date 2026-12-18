# #1
# file = open("students.txt", "w", encoding="utf-8")
# print(file.write("Rahul"))
# file.close()

# #2
# file=open("message.txt","r",encoding="utf-8")
# print(file.read())

# #3
# file=open("subjects.txt","r",encoding="utf-8")
# print(file.readline().strip())
# print(file.readline().strip())
# file.close()

# #4
# file=open("colors.txt","r",encoding="utf-8")
# print(file.readlines())
# file.close()

# #5
# file=open("students2.txt","a",encoding="utf-8")
# print(file.write("\namit "))
# file.close()

# #6
# file=open("notes.txt","r",encoding="utf-8")
# count=0
# for line in file:
#     count=count+1
#     print(line)
# print(count)

# #7
# file=open("story.txt","r",encoding="utf-8")
# count=file.read().split()
# print(len(count))

# #8
# with open("marks.txt", "r", encoding="utf-8") as file:
# a=file.readlines()
# az=[]
# for i in range(len(a)):
#     z=int(i)
#     az.append(z)
# print(az)

# #10
# with open("data/marks.txt", "r") as file:
#     content = file.read()
#     print(content, end="")

# #12
# with open("raw.txt", "r") as file:
#     lines = file.readlines()
# with open("clean.txt", "w") as file:
#     for line in lines:
#         if line.strip() != "":
#             file.write(line)

# #14
# search = input("enter ").lower()

# count = 0

# with open("message1.txt", "r") as file:
#     for line in file:
#         words = line.lower().split()

#         for word in words:
#             if word == search:
#                 count =count+ 1

# print(count)

