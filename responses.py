
#class ApiResponse(BaseModel, Generic[T]):

def api_response(data =None, msg= "Success"):
    return{
        "success": True,
        "msg": "Success",
        "data": data
    }

