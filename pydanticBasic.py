from pydantic import BaseModel, EmailStr, Field

class student(BaseModel):
    id : int = Field(..., description="The ID of the student", example=1001)
    name : str = Field(..., description="The name of the student", example="John Doe")
    age : int = Field(...,gt=18, lt=35, description="The age of the student", example=20)
    department : str = Field("CSE", description="The department of the student", example="CSE")
    email : EmailStr = Field(..., description="The email of the student", example="john.doe@example.com")
    semester : int = Field(...,gt=0, lt=9, description="The semester of the student", example=4)


s = student(id=1001, name="John Doe", age="20", department="CSE", email="john.doe@example.com", semester=4)
#pydantic auto convert age="20" to age=20
#gt= greater than, lt=less than
print (s.age, s.department, s.semester)


class EmailModel(BaseModel):
    name: str
    email: EmailStr

email = EmailModel(name="John Doe", email="juel@gmail.com")
print(email.email)