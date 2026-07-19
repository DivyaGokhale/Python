from fastapi import FastAPI,Path,HTTPException,Query,Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Optional
import json
import time
import logging
import datetime

logging.basicConfig(level=logging.INFO,format="%(asctime)s | %(message)s")

origins=[    
    "http://localhost:3000"
]

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True, # allows cookies and authorization headers
    allow_methods=["*"],
    allow_headers=["*"]
)
class Patient(BaseModel):
    id: Annotated[int,Field(...,description='ID of patient')]
    name: Annotated[str,Field(...,description='Name of patient')]
    age: Annotated[int,Field(...,gt=0,lt=100,description='Age of patient')]
    city: Annotated[str,Field(...,description='City of patient')]
    height: Annotated[float,Field(...,description='Height of patient in cm')]
    weight: Annotated[float,Field(...,description='Weight of patient in kgs')]  

    @computed_field
    @property
    def bmi(self)->float:
        bmi=round((self.weight)/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi<18.5:
            return 'Underweight'
        elif self.bmi<25:
            return 'Normal'
        elif self.bmi<30:
            return 'Overweight'
        else:
            return 'Obese'

class Patient_Update(BaseModel):
    name: Annotated[Optional[str],Field(default=None)]
    age: Annotated[Optional[int],Field(default=None)]
    city: Annotated[Optional[str],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None)]
    weight: Annotated[Optional[float],Field(default=None)]


def load_data():
    with open('patient.json') as f:
        data=json.load(f)
        return data

def save_data(data):
    with open('patient.json','w') as f:
        json.dump(data,f)

# middleware to log the response time,http method,status_code
@app.middleware("http")
async def timer(request:Request,call_next):
    start=time.time()
    response=await call_next(request)
    end=time.time()
    logging.info(
        "%s | %s | %s | %s | %s",
        datetime.datetime.now(),
        request.method,
        request.url.path,
        #request.status_code,
        end-start
    )
    return response

@app.get("/view",response_model=list[Patient])
def view():
    data=load_data()
    return data

@app.get("/patient/{id}",response_model=Patient)
def view_patient(id:int=Path(...,gt=0,lt=100,description='ID of the patient',example=1)):
    patients=load_data()

    for patient in patients:
        if patient['id']==id:
            return patient
    raise HTTPException(status_code=404,detail='Patient not found')
        

@app.get('/sort')
async def sort_patients(sortby:str=Query(...,description='Sort by height,weight or bmi'),orderby:str=Query('asc',description='Sort in ascending or descending order')):
    valid_fields=['height','weight','bmi']

    if sortby not in valid_fields:
        raise HTTPException(status_code=400,detail=f'Choose from {valid_fields}')
    
    if orderby not in ['asc','desc']:
        raise HTTPException(status_code=400,detail='Select ascending or descending')
    
    data=load_data()
    sortorder=True if orderby=='desc' else False

    sorted_data=sorted(data,key=lambda x:x.get(sortby,0),reverse=sortorder)

    return sorted_data

@app.post('/create',response_model=Patient)
def create_patient(patient:Patient):
    data=load_data()

    for p in data:
        if p['id']==patient.id:
            raise HTTPException(status_code=400,detail='Patient already exists')
    
    data.append(patient.model_dump())

    save_data(data)
    return JSONResponse(status_code=201,content={'message':'Patient created successfully'})

@app.put("/update/{id}")
def update_patient(id:int,update: Patient_Update):

    data=load_data()

    for index,patient in enumerate(data):
        if patient["id"]==id:
            updated_fields = update.model_dump(exclude_unset=True)
            patient.update(updated_fields)
            data[index]=patient
            save_data(data)

            return {
                "message":f"Patient {id} updated successfully",
                "patient":patient
            }

    raise HTTPException(
        status_code=404,
        detail="Patient not found"
    )

@app.delete('/delete/{id}')
def delete_patient(id:int):
    data=load_data()

    for index,value in enumerate(data):
        if value["id"]==id:
            data.pop(index)

            save_data(data)

            return JSONResponse(status_code=200,content={'message':f'Patient {id} deleted successfully'})
    
    raise HTTPException(status_code=404,detail='Patient not found')