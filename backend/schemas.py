from pydantic import BaseModel


class MissingPersonCreate(BaseModel):

    name: str

    age: int

    gender: str

    city: str

    image_path: str


class MissingPersonResponse(BaseModel):

    id: int

    name: str

    age: int

    gender: str

    city: str

    image_path: str

    status: str

    class Config:
        from_attributes = True



class MissingPersonUpdate(BaseModel):

    name: str

    age: int

    gender: str

    city: str

    image_path: str

    status: str