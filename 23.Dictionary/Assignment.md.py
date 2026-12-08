# #1
# a={"name":"asha","age":19}
# print(a)

# #2
# a={"name":"Ravi","city":"Pune"}
# print(a["city"])

# #3
# a={"item":"pen","price":10}
# a["price"]=1 
# print(a)

# #4
# a={"name":"mira"}
# a["course"]="Python"
# print(a)

# #5
# a={"red":"#f00","green":"#0f0","blue":"#00f"}
# a.pop("green")
# print(a)

# #6
# a={"math":90,"science":8 ,"english":88}
# for keys,values in a.items():
#     print(keys,values)

# #7
# a={"name":"arun","age":20}
# print(a.get("city","unknown"))

# #8
# a={"book":120,"pen":15,"bag":500}
# count=0
# for va in a.values():
#     count=count+va
# print(count)

# #9
# a={"a":1,"b":2}
# z={"b":5,"c":3}
# a.update(z)
# print(a)

#10
string=["apple","pear","apple","mango","pear","apple"]
count={}


# #11
# a={"asha":82,"ravi":92,"mina":88}
# count=0
# k=0
# for keys,values in a.items():
#     if count<values:
#         count=values
#         k=keys     
# print(k,count)

# #12
# a={"asha":{"math":90,"science":85},"ravi":{"math":78,"science":92}}
# print(a["ravi"]["science"])

# #13
# a={"asha":101,"ravi":102,"mina":103}
# z={}
# for key,valu in a.items():
#     z[valu]=key
# print(z)

# #14
# a={"tea":40,"coffee":80,"juice":80,"water":20}
# for keys,value in a.items():
#     if value>=60:
#         print(keys)

#15
a={"sales":["asha","ravi"],"tech":["mina","ravi"]}
for keys,values in a.items():
    print(f"{values} : {keys}")