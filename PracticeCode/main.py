from fastapi import FastAPI, HTTPException, Response, status , Query
#HTTPException stuff like 4XX
  

from pydantic import BaseModel , Field #validates for me 

app = FastAPI()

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



products = [
    {"id":1, "name":"screen", "price":100},
    {"id":2, "name":"Desk", "price":700},
    {"id":3, "name":"AbuLayla", "price":1}
      #  ,{"name":"aaa", "price":1}  #it will trigger the outer crash because 
]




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
Yes, got you. I only moved the finished topics from **TO COVER NEXT** into **COVERED SO FAR**, and removed them from the remaining study list.

1) TOPICS WE COVERED SO FAR
==================================================

1. REST vs FastAPI
- REST is an API design style.
- FastAPI is a Python framework used to build APIs.
- FastAPI can be used to build REST APIs.

2. REST Mental Model
- URL = resource / thing.
- HTTP method = action.
- Good REST style: GET /products
- Bad style: /getProducts

3. Project Setup
- Created a project folder.
- Created a virtual environment using:
  python -m venv .venv
- Activated the environment.
- Installed FastAPI and Uvicorn using:
  pip install fastapi uvicorn

4. venv vs pip vs uvicorn
- venv = private Python environment for the project.
- pip = installs external Python libraries.
- uvicorn = server that runs the FastAPI app.

5. First FastAPI App
- Created main.py.
- Created the app using:
  app = FastAPI()
- Ran it using:
  uvicorn main:app --reload

6. First Route
- Built:
  GET /
- Learned:
  @app.get("/")
  def home():
      return {"msg": "lets see if this works"}
- Learned that FastAPI turns Python dictionaries into JSON responses.

7. Swagger / Docs
- FastAPI automatically provides Swagger UI at:
  http://127.0.0.1:8000/docs
- Practiced testing endpoints from Swagger.
- Compared Swagger with Postman.

8. GET /products
- Created fake products list in Python.
- Built:
  GET /products
- Returned all products.

9. GET /products/{product_id}
- Built:
  GET /products/1
- Learned path parameters.
- Learned that {product_id} in the URL connects to product_id in the function.

10. product_id: int
- Learned that product_id: int makes FastAPI validate the URL parameter.
- /products/1 works.
- /products/j gives 422 validation error before entering the function.

11. Dictionary Access
- Learned why product["id"] is correct.
- Learned why product[id] is wrong.
- Dictionary keys like "id", "name", "price" need quotes.

12. HTTP Status Codes
- 200 OK = success.
- 201 Created = new resource created.
- 404 Not Found = item does not exist.
- 405 Method Not Allowed = URL exists but method is not allowed.
- 422 Unprocessable Content = validation error.
- 500 Internal Server Error = server/code problem.

13. HTTPException
- Used HTTPException for business/data errors.
- Example:
  raise HTTPException(status_code=404, detail="Product not found")
- Learned FastAPI handles validation errors automatically, but we handle cases like product not found.

14. try/except Discussion
- Tested try/except for experimenting.
- Learned why returning {"full_error": repr(e)} is not good API design because it can return 200 OK even when the server had an error.
- Kept it temporarily for learning/debugging.

15. POST /products
- Built:
  POST /products
- Learned POST creates a new resource inside the products collection.
- This follows the PDF idea: use POST on the collection, not /createProduct.

16. Request Body
- Learned that POST sends data in the request body.
- Tested in Postman using:
  Body -> raw -> JSON
- Example body:
  {
    "name": "Chair",
    "price": 75
  }

17. Pydantic BaseModel
- Added:
  class ProductCreate(BaseModel):
      name: str
      price: float
- Learned that BaseModel validates incoming JSON.
- Missing price gives validation error.
- Wrong price type gives validation error.

18. Creating New Product
- Used incoming product data:
  product.name
  product.price
- Built new_product dictionary.
- Added it to the list using:
  products.append(new_product)
- Checked with GET /products that the product was added.

19. Python Syntax Mistake: Dict Inside Set
- Accidentally wrote extra curly braces around a dictionary.
- Learned that:
  {"id": 1}
  is a dictionary.
- But:
  { {"id": 1} }
  tries to create a set containing a dictionary and causes:
  TypeError: cannot use 'dict' as a set element

20. 201 Created
- Improved POST to return:
  201 Created
- Used:
  @app.post("/products", status_code=status.HTTP_201_CREATED)
- Learned that 201 is better than 200 when a new resource is created.

21. Response Object
- Used:
  response: Response
- Learned it gives access to the outgoing response so we can modify headers.

22. Location Header
- Added:
  response.headers["Location"] = f"/products/{new_id}"
- Learned that Location tells the client where the new product now lives.
- Example:
  Location: /products/4
- This follows the PDF recommendation: after creating a resource, return 201 Created and Location header.

23. Headers
- Reviewed Location header.
- Learned Content-Type.
- Checked basic response headers in Postman.
- Learned that headers are extra information sent with the request or response.

24. Postman Practice
- Tested GET /
- Tested GET /products
- Tested GET /products/1
- Tested GET /products/999
- Tested POST /products
- Tested bad JSON validation
- Checked response status like 201 Created
- Checked response headers like Content-Type and Location

25. Query Parameters
- Example:
  GET /products?max_price=100
- Difference between:
  /products/1 = path parameter
  /products?max_price=100 = query parameter
- Filtering collections using query params.
- PDF connection: designing query URLs and filtering collections.

26. More Filtering
- Filter by name.
- Filter by min_price and max_price.
- Combine filters.

27. DELETE /products/{product_id}
- Delete one product.
- Return correct status code.
- Learn when to return 200, 204, or 404.
- PDF connection: use HTTP DELETE for delete behavior.

28. PATCH /products/{product_id}
- Update part of a product.
- Example: update only price.
- Learn why PATCH is safer than PUT for partial updates.
- PDF connection: the PDF recommends PATCH because PUT replaces the whole resource.

29. PUT /products/{product_id}
- Replace the whole product.
- Difference between PUT and PATCH.
- Practice with Postman.

30. Better Validation
- Prevent empty name.
- Prevent negative price.
- Use Pydantic validation rules.
- Learn better error responses.

31. Cleaner Error Handling
- Remove temporary try/except.
- Learn when to return 400, 404, 409, and 500.
- PDF connection: good error design and useful error messages.

32. Response Models
- Create ProductResponse model.
- Control what the API returns.
- Separate input model from output model.

33. Better ID Generation
- Current simple method: len(products) + 1.
- Why it can cause duplicate IDs after deletion.
- Improve it using max ID + 1.

34. Collections Design
- Return products as a plain list first.
- Later compare with PDF style collection object:
  {
    "self": "/products",
    "kind": "Collection",
    "contents": [...]
  }

35. Pagination
- Example:
  GET /products?limit=10&offset=0
- PDF connection: pagination and partial responses.

36. Full CRUD API
- GET all products
- GET product by ID
- POST create product
- PATCH update product
- PUT replace product
- DELETE product

==================================================
2) TOPICS TO COVER NEXT
==================================================

1. Database Introduction With MongoDB
- Replace in-memory Python list with MongoDB.
- Learn why current products disappear after server restart.
- Connect FastAPI to MongoDB.
- Use PyMongo as the Python driver.
- Store products in a MongoDB collection instead of a Python list.
- Test that products stay saved after restarting FastAPI.
- crud 

2. Code Organization
- Move from one main.py file to cleaner structure.
- Example:
  main.py
  models.py
  database.py
  routes/products.py
- Keep models, database connection, and routes separated.

3. REST PDF Topics To Connect Later
- Designing representations.
- Use JSON.
- Keep JSON simple.
- Designing URLs.
- Nouns are good, verbs are bad.
- Handling errors.
- 201 Created + Location header.
- PATCH vs PUT.
- Collections.
- Pagination.
- Versioning basics.

==================================================
3) OPTIONAL, LATER / ADVANCED TOPICS FROM THE PDF
==================================================

1. Accept header
- Client says what response format it wants.

2. Allow header
- Server says which HTTP methods are allowed.

3. Content-Location header
- Server says the canonical URL of the returned resource.

4. ETag / If-Match
- Used to avoid update conflicts.

5. Links in responses
- Example:
  "self": "/products/1"

6. Partial response
- Example:
  GET /products?fields=id,name

7. Modeling actions RESTfully
- How to design actions like cancel, pause, start, approve.

8. Authentication / OAuth
- Basic API security later.

9. SDK topic
- How APIs may provide client libraries.

10. SQLite and PostgreSQL alternative path
- SQLite is a simple local SQL database file.
- PostgreSQL is a stronger SQL database server for real production apps.
- We are skipping them for now because we will continue with MongoDB.

"""