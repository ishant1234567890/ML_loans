import json

def search(k):
    with open("data_names.json", "r") as file:
        data = json.load(file)

    if data[0]["name"] == "ram":
        print("yellow")
    else:
        print("red")
        data.append([{
            "name" : "ishant",
            "type" : "sql"
        }])
       

