
from fastapi import FastAPI
from routes.users import router as users_router

#create or update
#file for db connection and config
#serializer for serializers, also to keep every part alone, model and view and controller for example
#file for function unified for response  (object, response ) for each   ########
#orm 
#query paramiter vs path variable
#api versioning


#routers

app = FastAPI()
app.include_router(users_router, prefix="/users", tags=["users"])





@app.get("/")
def home():
    return {"Massage":"Its home sweet home. we start from here!"}


    
