# crud/student.py
# 
from app.db.database import students_collection
from bson import ObjectId

def create_student(student):
    try:
        print("CRUD Started")

        student_dict = student.model_dump()
        print("Student Data:", student_dict)

        result = students_collection.insert_one(student_dict)

        print("Inserted ID:", result.inserted_id)

        return {
            "message": "Student Registered Successfully",
            "id": str(result.inserted_id)
        }

    except Exception as e:
        print("ERROR:", repr(e))
        raise

# get all student
def get_all_students(): 
    students=list(students_collection.find())

    for student in students:
        student["_id"]=str(student["_id"])

    return{
        "message":"Students Fetched Successfully",
        "data":students
    } 


# student profile
def get_student_profile(student_id):
    student=students_collection.find_one({
        "_id":ObjectId(student_id)
    })

    if student is None:
        return{
            "sucess": False,
            "message":"Student not found"
        }
    
    return {
        "success":True,
        "data":{
             "id": str(student["_id"]),
            "first_name": student["first_name"],
            "last_name": student["last_name"],
            "email": student["email"],
            "phone": student["phone"]
        }
    }


# update profile
def update_student(student_id, student):

    result = students_collection.update_one(
        {"_id": ObjectId(student_id)},
        {
            "$set": student.model_dump()
        }
    )

    if result.matched_count == 0:
        return {
            "success": False,
            "message": "Student not found"
        }

    return {
        "success": True,
        "message": "Profile Updated Successfully"
    }


