import json

try:
    with open('users.json','r',encoding='utf-8') as f:
        data=json.load(f) # Deserialize JSON to Python object 

    for i in data:
        print(i)

    print(type(data))

except FileNotFoundError as e:
    print(e)
except json.JSONDecodeError as e:
    print(e)


data.append(  # adds entry to the json array
    {
    "id": 4,
    "name": "Alice Carol ",
    "email": "alice@gmail.com",
    "role": 'user'
    }
)

# writes the new data to the json file
with open('users.json','w') as f:
    json.dump(data,f,sort_keys=True)

