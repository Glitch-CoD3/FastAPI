from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

# Loader 
def load_student_data():
    with open("student.json", "r") as f:
        data = json.load(f)
        return data["students"]
    

@app.get('/')
def hello():
    return {"message": "Hello, World!"}

@app.get('/api')
def api():
    return {"message": "This is the API endpoint"}



@app.get('/students')
def students():
    return load_student_data()

"""
Path parameters example: /students/1001

"""
@app.get('/students/{student_id}')
def get_student(student_id: str = Path (..., 
                                        description="The ID of the student to retrieve",
                                           example="1001")):
    student = load_student_data()
    if student_id not in student:
        raise HTTPException(
            status_code=404,
            detail= f"Student not found with ID : {student_id}"
        )
    return student[student_id]


"""
Query parameters example: /filter?department=CSE

"""
@app.get('/filter')
def filter_students(department: str = Query(None,
                                             description="Department to filter students by", 
                                             example="CSE")):
    data = load_student_data()

    if department is None:
        return data

    filtered = {}
    for student_id, info in data.items():
        if info["department"].lower() == department.lower():
            filtered[student_id] = info
    return filtered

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
        "Total students": len(data),
        "students": paginated_students
    }