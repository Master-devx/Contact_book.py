import json

Contacts = [
    {"Name": "jack", "Age": "44", "City": "canada"},
    {"Name": "jacob", "Age": "45", "City": "california"}
    
    ]
    
print(Contacts)
print(type(Contacts))

with open("contacts.json", "w") as file:
    json.dump(Contacts, file, indent = 4)
    
    print("saved !")
    
with open("Contacts.json", "r") as file:
    loaded = json.load(file)
    
print(loaded)
print(type(loaded))

New_contacts = {
    
    "Name": input("enter your name:"),
    "Age": int(input("enter your age: ")),
    "City": input("enter your city name: ")

}

loaded.append(New_contacts)

with open("contacts.json", "w") as file:
    json.dump(loaded, file, indent = 4)
    
    
with open("contacts.json", "r") as file:
    loadedd = json.load(file)
     
for Contact in loaded:   
    print(f"{Contact['Name']} - {Contact['Age']} - {Contact['City']}")

 



    