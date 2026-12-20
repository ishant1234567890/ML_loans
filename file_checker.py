import json
def search(name,type):
    with open("data_names.json", "r") as file:
        data = json.load(file)
        if {"name" : name, "type" : type} in data:
            print("yes")
        elif not data:
            data.append({"name" : name, "type" : type})
            with open("data_names.json", "w") as file:
                json.dump(data,file,indent=4)
        else: 
            data.append({"name" : name, "type" : type})
            with open("data_names.json", "w") as file:
                json.dump(data,file,indent=4)