from datetime import datetime
from bson import ObjectId

from app.utils.hash import hash_password
from app.db.database import role_base_registration

async def register_user(user):
    # Check Mobile
    mobile_exist = role_base_registration.find_one({"mobile": user.mobile})

    if mobile_exist:
        return {
            "success": False,
            "message": "Mobile number already registered"
        }

    # Check Email
    email_exist = role_base_registration.find_one({"email": user.email})

    if email_exist:
        return {
            "success": False,
            "message": "Email already registered"
        }

    # Generate Username
    birth_year = str(user.dob.year)
    username = user.name[:4].lower().replace(" ", "") + birth_year

    count = role_base_registration.count_documents({
        "username": {"$regex": f"^{username}"}
    })

    if count > 0:
        username = f"{username}{count+1}"

    # Generate User ID
    total_users = role_base_registration.count_documents({})
    user_id = f"USR{total_users+1:06d}"

    # Prepare Document
    user_data = {
        "user_id": user_id,
        "username": username,
        "name": user.name,
        "dob": str(user.dob),
        "mobile": user.mobile,
        "email": user.email,
        "gender": user.gender,
        "role": user.role,
        "password": user.password,
        "is_active": True,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }

    result = role_base_registration.insert_one(user_data)

    return { 
        "success": True,
        "message": "Registration successful",
        "data": {
            "id": str(result.inserted_id),
            "user_id": user_id,
            "username": username,
            "role": user.role
        }
    }