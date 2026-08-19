from pydantic import BaseModel, EmailStr , Field
from typing import Optional

class Student (BaseModel):
    
    name:str ='nitesh'
    age:Optional[int]=None
    Email: EmailStr
    cgpa: float =Field(gt=0,lt=10 , default=5,  description='A decimal value representing the cgpa of student')
new_student = {'age':'32'  , 'email': 'abc@gmail.com' }

student = Student(**new_student)

print(student)    