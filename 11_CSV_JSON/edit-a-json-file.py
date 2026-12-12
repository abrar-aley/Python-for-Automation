import os, json, csv

SANDBOX = "D:/Learnings/sandbox"
if not os.path.exists(SANDBOX):
    os.mkdir(SANDBOX)
os.chdir(SANDBOX)

with open("students.json") as f:
    data=json.load(f)
data["Abrar"]=100
data["Ali"]=40
del(data["Ahmed"])

with open("students.json","w")as f:
    json.dump(data,f,indent=2)