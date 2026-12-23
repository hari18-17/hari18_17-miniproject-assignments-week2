import json

d={
    "name":"Hari",
    "age":20,
    "department":"ece",
    "skills":["python","c","Java"]
    }

f=open("context.json","w")
json.dump(d,f,indent=4)
f.close()

file=open("context.json","r")

l=json.load(file)

print("student details")

print("Name : ",l["name"])
print("Age : ",l["age"])
print("Department : ",l["department"])
print("skills : ",l["skills"])

file.close()
