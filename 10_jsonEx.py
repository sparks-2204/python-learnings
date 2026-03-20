import json

people_string = '''
{
    "people" : [
        {
            "name" : "John Smith",
            "phone" : "1234567890",
            "emails" : ["john@bogusemail.com", "john@work.com"],
            "has_license" : false
        }, {
            "name" : "Jane Doe",
            "phone" : "09876543212",
            "emails" : ["jane@bogusemail.com", "jane@work.com"],
            "has_license" : true
        }
    ]
}
'''

data = json.loads(people_string)
print(data)

for people in data['people']:
    print(people['name'])
    
new_string = json.dumps(data, indent=2, sort_keys=True)
print(new_string)

# Load method loads a file into a python object, loads method loads a string into a python object

