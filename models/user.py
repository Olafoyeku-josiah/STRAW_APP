from datetime import datetime 
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import Column , Integer, String, Boolean, DateTime
from straw.__init__ import db 
from schemas import RoleEnum
class User(db.Model):
    __tablename__="users"

    id =Column(Integer,primary_key=True)
    username=Column(String(100), nullable=False)
    email=Column(String(120), unique=True, nullable=False)
    password_hash=Column(String(256), unique=True, nullable=False)
    role=Column(String(50), default=RoleEnum.agent.value)
    date_created=Column(DateTime,default=datetime.utcnow)
    Is_active=Column(Boolean, default=True)

    def set_password(self, password: str):
        self.password_hash=generate_password_hash(password)

    def check_password(self, password: str):
        return check_password_hash(self.password_hash, password)


    def to_dict(self):
        return{
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.date_created
        }