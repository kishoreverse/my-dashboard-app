from sqlalchemy.orm import Session
from app.models.user_model import User

class UserRepository:
    def create(self, db: Session, data):
        user = User(name=data.name, email=data.email)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def get_all(self, db: Session):
        return db.query(User).all()

    def get_by_id(self, db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()

    def delete(self, db: Session, user_id: int):
        user = self.get_by_id(db, user_id)
        if user:
            db.delete(user)
            db.commit()
        return user