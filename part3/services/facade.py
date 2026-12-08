#!/usr/bin/python3
# app/services/facade.py
from app.repositories.user_repository import UserRepository


class HBnBFacade:
    def __init__(self):
        self.user_repo = UserRepository()
        # Keep other repositories wired here as they are migrated

    def create_user(self, user_data):
        password = user_data.get("password")
        user = User(
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            email=user_data["email"],
            password=password,
            is_admin=user_data.get("is_admin", False),
        )
        self.user_repo.add(user)
        return user

    def get_user(self, user_id):
        return self.user_repo.get(user_id)

    def get_user_by_email(self, email):
        return self.user_repo.get_user_by_email(email)

    def get_all_users(self):
        return self.user_repo.get_all()

    def update_user(self, user_id, user_data):
        user = self.user_repo.get(user_id)
        if not user:
            return None
        payload = dict(user_data)
        if "password" in payload and payload["password"]:
            user.hash_password(payload.pop("password"))
        self.user_repo.update(user_id, payload)
        return self.user_repo.get(user_id)
