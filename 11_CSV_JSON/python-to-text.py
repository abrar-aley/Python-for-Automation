import os, json, csv

SANDBOX = "D:/Learnings/sandbox"
if not os.path.exists(SANDBOX):
    os.mkdir(SANDBOX)
os.chdir(SANDBOX)

data= {"name":"Ali", "courses":["Bio","Physics","Chemistry"],"married":False,"sibilings":None}

string= json.dumps(data)
print(string)
print(type(string))