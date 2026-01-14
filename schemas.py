from pydantic import BaseModel, Field


class UserBase(BaseModel):
    name: str
    age: int

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: int
    class Config:
        orm_mode = True


class PostBase(BaseModel):
    title: str
    body: str
    author_id: int

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id: int
    author: UserResponse
    class Config:
        orm_mode = True

# class UserCreate(BaseModel):
#     name: Annotated[
#         str, Field(..., title="Imya", min_length=2, max_length=20)
#     ]
#     age: Annotated[int, Field(..., title="Vozrast polzovatelya", ge=1, le=120)]



