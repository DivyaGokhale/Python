from pydantic import BaseModel,EmailStr,StrictInt,Field
import csv 
import json

class Person(BaseModel):
    id:StrictInt
    name:str
    age:int=Field(lt=0,gt=100)
    country:str
    email:EmailStr

class User(BaseModel):
    id:int
    name:str
    email:EmailStr
    role:str

# using csv
with open('basic-data.csv','r') as f:
    reader=csv.DictReader(f)
    person=[Person.model_validate(row) for row in reader]

# using json
with open('users.json','r') as f:
    json_data=json.load(f)
    user=[User.model_validate_json(json_data)]
    
