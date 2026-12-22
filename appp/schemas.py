from pydantic import BaseModel,Field,EmailStr,ConfigDict
from typing import Literal

class UserCreate(BaseModel):
    username : str = Field(min_length=3)
    email :	EmailStr
    password : str = Field(min_length=8)

class UserResponse(BaseModel):
    id : int
    username : str
    email :	EmailStr
    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8)

class JobCreate(BaseModel):
    title : str
    description : str
    location : str
    salary : int = Field(ge=0)

class JobResponse(BaseModel):
    id : int
    title : str
    description : str
    location : str
    salary : int 
    recruiter_id : int
    model_config = ConfigDict(from_attributes=True)


class ApplicationResponse(BaseModel):
    id: int
    job_id: int
    applicant_id: int
    status: str
    model_config = ConfigDict(from_attributes=True)

class ApplicationStatusUpdate(BaseModel):
    status : Literal["accepted","rejected"]