import os, json, csv

SANDBOX = "D:/Learnings/sandbox"
if not os.path.exists(SANDBOX):
    os.mkdir(SANDBOX)
os.chdir(SANDBOX)

students = {
    "Ali": 85,
    "Ahmed": 92,
    "Sara": 78
}

with open("students.json","w")as f:
    json.dump(students,f,indent=2)

with open("students.json") as f:
    data=json.load(f)
for name,marks in data.items():
    print(name,marks)