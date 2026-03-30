from flask_login import UserMixin
from sqlalchemy import Column, Integer, String
from models import db  # ✅ Correctly import shared db instance

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password = Column(String(200), nullable=False)  # hashed password
    role = Column(String(20), default='user')  # 'admin' or 'user'

    def get_id(self):
        return str(self.id)

    def __repr__(self):
        return f'<User {self.username}>'
