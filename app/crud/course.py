from app.db.database import courses_collection

def create_course(course):
    #checking duplicate course
    existing_course=courses_collection.find_one(
        {"course_name":course.course_name}
    
    )

    if existing_course:
        return{
            "message":"Course alreday exists"
        }
    
    course_dict=course.model_dump()

    result=courses_collection.insert_one(course_dict)

    return{
        "message":"Course Created Successfully",
        "id":str(result.inserted_id)
    }




def get_all_courses():

    courses = list(courses_collection.find())

    for course in courses:
        course["_id"] = str(course["_id"])

    return {
        "message": "Courses fetched successfully",
        "data": courses
    }