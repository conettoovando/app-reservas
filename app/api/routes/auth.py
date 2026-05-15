from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate, UserResponse
from app.services.use_service import UserService
from app.db.session import get_db

from app.core.jwt import create_access_token, create_refresh_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)

    existing_user = service.get_by_email(user_data.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email ya registrado")
    
    user = service.create_user(
        email=user_data.email,
        password=user_data.password
    )
    
    return user

@router.post("/login")
def login(user_data: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)

    try:
        user = service.authenticate_user(
            email=user_data.email,
            password=user_data.password
        )
    except ValueError:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    access_token = create_access_token({"sub": str(user.id)})
    refresh_token = create_refresh_token({"sub": str(user.id)})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }