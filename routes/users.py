from fastapi import APIRouter, HTTPException, status, Query
from pymongo.errors import DuplicateKeyError
from pymongo import ReturnDocument

from database import users_collection
from schemas import UserCreate, UserUpdate, UserResponse, UsersListResponse, ApiResponse
from serializers import user_serializer, users_serializer


from responses import api_response

router = APIRouter()


@router.get("", response_model=ApiResponse[UsersListResponse])
def get_users( 
                page:int = Query(default=1, ge=1),
                limit:int = Query(default=10, ge=1,le=100)
                ):
    skip = (page - 1) * limit


    #users = []
    #all_users = users_collection.find().skip(skip).limit(limit)
    #for user in all_users:
        #users.append(user_serializer(user))
    
    all_users = users_collection.find().skip(skip).limit(limit)
    users = users_serializer(all_users)
    return api_response({
        "page": page,
        "limit": limit,
        "data": users
    })







@router.post("", status_code= status.HTTP_201_CREATED, response_model=ApiResponse[UserResponse])
def create_user(user:UserCreate):

    existing_user = users_collection.find_one({"username": user.username})
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    new_user = {
        "username": user.username,
        "fullname": user.fullname,
        "phone_number": user.phone_number,
        "age": user.age       
    }

    

    print("Before the insert:", new_user)
    new = users_collection.insert_one(new_user)
    print("After the insert:", new_user)

    if not new:
        raise HTTPException(status_code=404, detail="User not found, check the entered data")  

    #return new_user    #server error
    return api_response((user_serializer(new_user)))




@router.get("/{username}", response_model=ApiResponse[UserResponse])
def get_user(username:str):
  #  try: 
        userfilter = {"username":username}

        document = users_collection.find_one(userfilter)
        #if not document:
          #  raise HTTPException(status_code=404, detail="Item not found")
   #     else: 
        document = user_serializer(document)
        print (document)
        return api_response(document)


    #except Exception as e:
    #    return {"full_error": repr(e)} 


@router.patch("/{username}", response_model=ApiResponse[UserResponse]) #partial update
def update_user(username:str, user: UserUpdate):
    

    userfilter = {"username":username}

    document = users_collection.find_one(userfilter)
    if not document:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = {}

 
    if user.username is not None:
        if user.username != username:
            existing_user = users_collection.find_one({"username": user.username})

            if existing_user:  #dup
                raise HTTPException(status_code=400, detail="Username already exists")

        update_data["username"] = user.username

    if user.fullname is not None:
        update_data["fullname"] = user.fullname

    if user.phone_number is not None:
        update_data["phone_number"] = user.phone_number

    if user.age is not None:
        update_data["age"] = user.age

    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")



    users_collection.update_one(
        userfilter,
        {"$set": update_data}
    )

    updated_document = users_collection.find_one(
        {
            "username": update_data.get("username", username)
        })

    return api_response(user_serializer(updated_document))  


"""
try:  
except DuplicateKeyError:
raise HTTPException(status_code=409, detail="Username already exists")
"""




@router.put("/{username}", response_model=ApiResponse[UserResponse])  #orm
def replace_user(username:str, new_user_data: UserCreate):

    userfilter = {"username":username}
   
    new_data= {
        "username": new_user_data.username,
        "fullname": new_user_data.fullname,
        "phone_number": new_user_data.phone_number,
        "age": new_user_data.age         
        }
    try:
        new_document= users_collection.find_one_and_replace ( 
            userfilter, 
            new_data ,
            return_document=ReturnDocument.AFTER
            )
        return api_response(user_serializer(new_document))


    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="Username already exists")




@router.delete("/{username}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(username:str):

    userfilter= {"username":username}
    document = users_collection.find_one(userfilter)
    
    if not document:
        raise HTTPException(status_code=404, detail="User not found")

    users_collection.delete_one(userfilter)

    return
    