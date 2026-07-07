
from pymongo import MongoClient
from fastapi import FastAPI, HTTPException, Response, status , Query
#HTTPException stuff like 4XX
  

from pydantic import BaseModel , Field #validates for me 

app = FastAPI()
client = MongoClient("mongodb://localhost:27017")
db = client["fastapi_db"]
products = db["products"]






class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

class ProductUpdate(BaseModel): 
    name: str | None = Field(default=None, min_length=1)
    price: float | None = Field(default=None, gt=0)

class ProductResponse(BaseModel): # like template, API decides what the client sees but the function still reteve everything
    id: int
    name: str
    price: float


'''
products = [
    {"id":1, "name":"screen", "price":100},
    {"id":2, "name":"Desk", "price":700},
    {"id":3, "name":"AbuLayla", "price":1}
      #  ,{"name":"aaa", "price":1}  #it will trigger the outer crash because 
]
'''



@app.get("/")
def home():
    return {"msg": "lets see if this works"}

#@app.get("/products")
#def  get_products():
     #return products





@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id:int): # # If product_id is not an int, FastAPI returns 422 as Unprocessable Content before entering this function

   #### product_id =int(product_id)  # /J   500 Internal Server Error
   # If we remove ": int" and manually convert int(product_id), bad input can crash unless we catch it.
   # # very intresting, if i validated here and removed the :int from the function it will just crash
   #else it will show the error in the website
    
    try: 
    #### product_id =int(product_id)   # error below inside the try:   repr(e)
        print("try")
        for product in products:
            if product['id'] == product_id:
                return product
      
    except Exception as e:  # crashes
        print(e)
        print(e)
        print(e)
     #   return(e)
        return {"full_error": repr(e)}      #but the problem it will give product is found 200 even tho its wrong
    
    raise HTTPException(status_code=404, detail="Product not found")  # its not in the loop.   # anything else
#when to use except, when to use raise, status code in raise, how it can be nested in except, validation in parameter place better






@app.post("/products", status_code= status.HTTP_201_CREATED)
def create_product(product:ProductCreate, response: Response):
   # new_id = len(products)+1 

    #new_product={
    #    "id":new_id, "name":product.name, "price":product.price
   # }

    new_id = max([product["id"] for product in products]) + 1

    new_product = {
        "id": new_id,
        "name": product.name,
        "price": product.price
    }
    
    products.append(new_product)

    response.headers["Location"] = f"/products/{new_id}"
    return new_product






@app.get("/products") #, response_model=list[ProductResponse]
def get_products(max_price: float | None = None, 
                 
                 limit: int= Query(10, ge=1, le=100),
                 offset: int =Query(0,ge=0)
                 
                 ):
    filtered = []
    
    for product in products:
        if max_price is None or product["price"] <=max_price:
            filtered.append(product)

    pagination  = filtered[offset: offset + limit]

    print(filtered)
  #  return filtered
    return {   #changing how will it looks and u can add more info and format it
        "count": len(filtered),
        "limit": limit,
        "offset": offset,
        "products": pagination 
    }






@app.delete("/products/{product_id}", status_code= 204)
def delete_product(product_id:int):
    for product in products:
        if product['id'] == product_id:
            products.remove(product)
            return
        
    raise HTTPException(status_code=404, detail="Item not found")



@app.patch("/products/{product_id}")
def update_product(product_id: int, updated_product: ProductUpdate):
    
    for product in products:
        if product['id'] == product_id:

            if updated_product.name is not None:
                product['name'] = updated_product.name

            if updated_product.price is not None:
                product["price"] = updated_product.price            
                
            return product
    
    raise HTTPException(status_code=404, detail="Product not found")


@app.put("/products/{product_id}")
def replace_product(product_id:int, new_product_data:ProductCreate):
    
    for product in products:

        if product['id'] == product_id:

             product['name'] = new_product_data.name
             product["price"] = new_product_data.price    
             return product
        

    raise HTTPException(status_code=404, detail="Product not found")
    

    














"""
def find_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return None

"""


"""
Here is the list we will follow:

1. Query Parameter vs Path Variable
   - When to use /users/{username}
   - When to use /users?page=1&limit=10
   - Add filters to your project

2. Response Models
   - UserResponse / ProductResponse
   - Control what the API returns
   - Hide MongoDB _id and return clean id

3. Serializer
   - What serializer means
   - Why we convert _id to string
   - Keep user_serializer clean

4. Unified Response Function
   - One response style for all APIs
   - Example: message, data, status
   - Use it in GET, POST, PATCH

5. Database Connection File
   - Move MongoDB connection outside main.py
   - Create database.py
   - Import users_collection

6. Code Organization
   - Split project into files
   - main.py
   - database.py
   - schemas.py
   - serializers.py
   - routes/users.py

7. API Versioning
   - /users vs /api/v1/users
   - Why companies use versions
   - Add v1 to your project

8. ORM vs ODM vs PyMongo
   - What ORM means
   - Why MongoDB uses ODM
   - Difference between PyMongo, MongoEngine, Beanie

9. Cleaner CRUD Style
   - Improve create_user
   - Improve update_user
   - Improve replace_user
   - Avoid repeated code slowly

10. Final Review
   - Check your full project
   - What is good
   - What can be improved
   - What to tell your manager you learned

"""