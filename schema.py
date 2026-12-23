from pydantic import BaseModel 


class Student_model(BaseModel):
    id:int
    name:str



class Employee_model(BaseModel):
    emp_id:int
    name:str
    department:str
    salary:int
    mob:str




class Update_Employee(BaseModel):

    name:str|None
    salary:float|None
    department:str|None 
    id:int|None
    
