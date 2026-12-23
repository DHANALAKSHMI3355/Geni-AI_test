import json

#create data
test_cases = {
    "id" : "TC_001",
    "title" : "Verify login success",
    "preconditions" : "Chrome browser",
    "steps" : "open-click-insert-check",
    "expected" : "login success"
}

#store data in json file
with open("test.json","w") as f:
    json.dump(test_cases,f,indent=2)

print("data saved successfully")

#load the data from the json file
with open("test.json","r") as f:
    loaded_data = json.load(f)

print("id : ",loaded_data["id"])
print("title : ",loaded_data["title"])
print("preconditions : ",loaded_data["preconditions"])
print("steps : ",loaded_data["steps"])
print("expected : ",loaded_data["expected"])