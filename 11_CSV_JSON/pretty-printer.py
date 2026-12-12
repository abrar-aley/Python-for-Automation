import os, json, csv

SANDBOX = "D:/Learnings/sandbox"
if not os.path.exists(SANDBOX):
    os.mkdir(SANDBOX)
os.chdir(SANDBOX)

data={"name":"Ali", "courses":["Bio","Physics","Chemistry"],"married":False,"sibilings":None}

print(json.dumps(data, indent=2, sort_keys=True))