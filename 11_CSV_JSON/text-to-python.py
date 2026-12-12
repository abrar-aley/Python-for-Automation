import os, json, csv

SANDBOX = "D:/Learnings/sandbox"
if not os.path.exists(SANDBOX):
    os.mkdir(SANDBOX)
os.chdir(SANDBOX)

string= '{"name": "Ali", "age": 20, "city": "Islamabad"}'
data= json.loads(string)
print(data["name"], data["age"], data["city"])
print(type(data))