from pydantic import EmailStr, constr, BaseModel
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username:str
    email:EmailStr
    role:str
    is_active: bool
    created_at: datetime

class RoleEnum(BaseModel):
    agent = "agent"
    user = "user"
    customer = "customer"
    manager = "manager"
    admin = "admin"

    class config:
        orm_mode=True