# #1
# import csv

# with open("students.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)  
#     for row in reader:
#         print(row[0],row[1])

# #2
# import csv

# products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]

# with open("products.csv", "w", newline="") as file:
#     q= csv.writer(file)
#     q.writerow(["name", "price"])
#     q.writerows(products)

# #3
# import csv

# employee = [103, "Amit"]

# with open("employees.csv", "a", newline="") as file:
#     q= csv.writer(file)
#     q.writerow(employee)

# #4
# import json

# with open("student.json", "r") as file:
#     student = json.load(file)

# print("name:", student["name"])
# print("age:", student["age"])
# print("course:", student["course"])

# #5
# import json

# profile = {
#     "name": "Ravi",
#     "skills": ["Python", "Git"],
#     "active": True
# }

# with open("profile.json", "w") as file:
#     json.dump(profile, file, indent=4)

# #6
# import csv

# total = 0
# count = 0

# with open("marks.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)
#     for row in reader:
#         total = total + int(row[1])
#         count = count + 1

#     average = total / count

#     print(total)
#     print(average)


# #8
# import csv

# search= input("Enter product name: ")

# found = False

# with open("products.2csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)
#     for row in reader:
#         if row[0]== search:
#             print(row[0] + row[1])
#             found = True
# if found == False:
#     print("Product not")

# #9
# import json

# with open("students.json", "r", encoding="utf-8") as file:
#     data = json.load(file)
# if len(data) == 0:
#     print("No students found")
# else:
#     highest = 0

   
#     for student in data:
#         if student["marks"] > highest:
#             highest = student["marks"]
# print(highest)



# #12
# import csv
# import json

# students = []

# with open("students.csv", "r", encoding="utf-8", newline="") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row)
#         data = {
#             "name": row["name"],
#             "marks": int(row["marks"])
#         }
#         print(data)
#         students.append(data)
# print(students)
# with open("students.json", "w", encoding="utf-8") as file:
#     json.dump(students, file, indent=4)