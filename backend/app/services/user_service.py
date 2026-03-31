from app.repositories.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def create_user(self, db, data):
        return self.repo.create(db, data)

    def get_users(self, db):
        return self.repo.get_all(db)

    def get_user(self, db, user_id):
        return self.repo.get_by_id(db, user_id)

    def delete_user(self, db, user_id):
        return self.repo.delete(db, user_id)