from app.db.database import students_collection
def login_user(login_data):
    
    user=students_collection.find_one({
        "email":login_data.email
    })

    if user is None:
        return{
            "success":False,
            "message":"Invaild Email"
        }
    
    if user["password"] !=login_data.password:
        return{
            "success":False,
            "message":"Invaild Password"
        }
    
    return{
        "success":False,
        "message":"Login Successful",
        
        "user":{
            "id": str(user["_id"]),
            "first_name": user["first_name"],
            "last_name": user["last_name"],
            "email": user["email"],
            "phone": user["phone"]
        }
    }
