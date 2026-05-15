from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine

from app.models.user import User
from app.api.routes import auth

app = FastAPI()

app.include_router(auth.router)

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "API funcionando"}