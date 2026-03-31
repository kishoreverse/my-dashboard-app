from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.user_schema import UserRequest
from app.config.database import SessionLocal
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])
service = UserService()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("")
def create_user(data: UserRequest, db: Session = Depends(get_db)):
    return service.create_user(db, data)


@router.get("")
def get_users(db: Session = Depends(get_db)):
    return service.get_users(db)


@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return service.get_user(db, user_id)


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return service.delete_user(db, user_id)