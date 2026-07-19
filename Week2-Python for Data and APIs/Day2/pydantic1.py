from pydantic import BaseModel,Field,field_validator,model_validator,StrictInt,EmailStr
from typing import Optional,List,Dict
from pydantic_settings import BaseSettings

class Address(BaseModel):
    city:Optional[str]=None
    pincode:str

# Model - Class with BaseModel parent class
class UserModel(BaseModel):
    id:StrictInt
    name:str
    course:str='Python' # default value
    age:int=Field(gt=0,lt=100) # constraint: age between 0 and 100
    email:EmailStr
    password:str
    confirm_password:str
    address:Address
    skills:List[str]
    marks:Dict[str,int]

    @field_validator('password','confirm_password')
    def password_match(cls,model):
        if model.password!=model.confirm_password:
            raise ValueError('Passwords do not match')
        return model


    # @model_validator(mode='after') - on entire model

user1=UserModel(id=720,name='Divya',roll_no=20,email='dpg@gmail.com',password='abc',confirm_password='abd',
                address=Address(pincode='415003',city='Pune'),
                skills=['Coding','Testing'],
                marks={
                    'OS':88,
                    'DBMS':85,
                    'CN':80
                })

print(user1)
print(user1.model_dump())
print(user1.model_dump_json()) # converts to json format

class Settings(BaseSettings):
    app_name:str
    debug:bool=False
    database_url:str

    class Config:
        env_file='.env'

settings = Settings(app_name="TestApp", database_url="sqlite:///:memory:")
print(settings)