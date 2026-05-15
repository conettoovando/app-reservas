from typing import cast
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password, verify_password

class UserService:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str) -> User:
        return self.db.query(User).filter(User.email == email).first()

    def create_user(self, email: str, password: str) -> User:
        hashed = hash_password(password)
        
        user = User(email=email, password=hashed)

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)   

        return user
    
    def authenticate_user(self, email: str, password: str) -> User:
        user = self.get_by_email(email)

        if not user:
            raise ValueError("Invalid email or password")
        
        hashed = cast(str, user.password)
        if not verify_password(password, hashed):
            raise ValueError("Invalid email or password")
        
        return user