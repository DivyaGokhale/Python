from fastapi import FastAPI,Path
from typing import List,Dict,Tuple

# object of FastAPI class that interacts with web browser
app=FastAPI()

class Rectangle:
    def __init__(self,w:int,h:int)->None:
        self.width=w
        self.height=h

def area(r:Rectangle)->int:
    return r.width*r.height

r1=Rectangle(10,8)
print('Area:',area(r1))

@app.get("/") # binds the function to the url and http method
async def index():
    return {'message':'Hello World'}

# path parameters
@app.get("/hello/{name}")
async def hello(name):
    return {'Name',name}

# query parameters - seperated using ? in the url and & between the parameters
@app.get("/hello1")
async def hello1(name:str,age:int=Path(...,ge=0,le=100)):
    return {'name':name,'age':age}