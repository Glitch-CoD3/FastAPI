# Create Virtual Environment

```jsx
RUN:
uv init --bare
uv add fastapi 
uv add pydentic
```

```jsx
Install: uv add uvicorn
Its run server 
RUN:
uvicorn main:app --reload

uvicorn filename:objectname --reload
```

## Error Handle

```python
 if student_id not in student:
        raise HTTPException(
            status_code=404,
            detail= f"Student not found with ID : {student_id}"
        )
```

## Path Parameters

```jsx
def get_student(student_id: str = Path (..., 
                                        description="The ID of the student to retrieve",
                                           example="1001")):
```

## Query Parameters

Query Parameter comes after the question mark in the url

```jsx
# localhoat:8000/filter?department=cse

@app.get('/filter')
def filter_students(department: str = Query(None, description="Department to filter students by", example="CSE")):
    data = load_student_data()

    if department is None:
        return data

    filtered = {}
    for student_id, info in data.items():
        if info["department"].lower() == department.lower():
            filtered[student_id] = info
    return filtered
```

## Sort Parameters

```jsx
"""
localhost:8000/sort?sort_by=age&order=asc or desc
localhost:8000/sort?sort_by=name&order=asc or desc
localhost:8000/sort?sort_by=semester&order=asc or desc
"""

@app.get('/sort')
def sort_students(
        sort_by: str ,
        order: str = Query("asc")
        ):
    data = load_student_data()

    if sort_by not in ["age", "name", "semester"]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort field: {sort_by}. Must be one of 'age', 'name', or 'semester'."
        )
    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid order: {order}. Must be 'asc' or 'desc'."
        )

    sorted_students = sorted(data.items(), key=lambda x: x[1][sort_by], reverse=(order == "desc"))
    return (sorted_students)
```

## Pagination

```python
"""
Pagination example: /paginate?page=1&limits=3
"""
@app.get('/paginate')
def paginate_students(page: int = Query(1, ge=1, description="Page number"),
                      limits: int = Query(3, ge=1, description="Number of students per page")):
    data = load_student_data()
    start = (page - 1) * limits
    end = start + limits
    paginated_students = dict(list(data.items())[start:end])

    #first convert to list 
    #then slice 
    # then convert back to dict
    
    return {
        "page":page,
        "limits":limits,
        "students": paginated_students
    }
```

PYDANTIC

```jsx
uv install pydantic
uv add 'pydantic[email]' or
pip install 'pydantic[email]'
```

```jsx
from pydantic import BaseModel, EmailStr, Field
```

```jsx
class student(BaseModel):
    id : int = Field(..., description="The ID of the student", example=1001)
    name : str = Field(...,gt=18, lt=35, description="The name of the student", example="John Doe")
    age : int = Field(..., description="The age of the student", example=20)
    department : str = Field("CSE", description="The department of the student", example="CSE")
    email : EmailStr = Field(..., description="The email of the student", example="john.doe@example.com")
    semester : int = Field(...,gt=0, lt=9, description="The semester of the student", example=4)

s = student(id=1001, name="John Doe", age="20", department="CSE", email="john.doe@example.com", semester=4)

#pydantic auto convert age="20" to age=20
#gt= greater than, lt=less than

print (s.age, s.department, s.semester)
```

```jsx
pip install 'pydantic[email]'
or
uv add 'pydantic[email]'

class EmailModel(BaseModel):
    name: str
    email: EmailStr

email = EmailModel(name="John Doe", email="juel")
print(email.email)
```
