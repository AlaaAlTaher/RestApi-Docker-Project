from fastapi import HTTPException

def user_serializer(user):
    if not user:
        raise HTTPException(status_code=404, detail="User not found, check the entered data")

    return {
        "id": str(user["_id"]),
        "username": user["username"],
        "fullname": user["fullname"],
        "phone_number": user["phone_number"],
        "age": user["age"]
    }



def users_serializer(users):
    result = []

    for user in users:
        result.append(user_serializer(user))

    return result
