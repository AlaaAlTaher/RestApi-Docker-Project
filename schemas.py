from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=20, pattern=r"^[a-zA-Z0-9_-]+$")
    fullname: str = Field(min_length=1, max_length=20)
    phone_number: str = Field(min_length=9, max_length=10, pattern=r"^[0-9]+$")
    age: int = Field(gt=0, lt=140)

class UserUpdate(BaseModel):
    username: str | None = Field(default=None,min_length=1, max_length=20, pattern=r"^[a-zA-Z0-9_-]+$")
    fullname: str | None = Field(default=None,min_length=1, max_length=20)
    phone_number: str | None = Field(default=None,min_length=9, max_length=10, pattern=r"^[0-9]+$")
    age: int | None = Field(default=None,gt=0, lt=140)

class UserResponse(BaseModel):
    id: str
    username: str
    fullname: str
    phone_number: str
    age: int

class UsersListResponse(BaseModel):
    page: int
    limit: int
    data: list[UserResponse]

class ApiResponse[T](BaseModel):
    success: bool
    msg: str
    data: T | None = None