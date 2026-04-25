import time
from db import DatabaseRepository

class EmailService:
    def send_welcome_email(self, email: str):
        print(f"Sending email to {email}")


        time.sleep(0.1) 

class UserService:

    def __init__(self, db_repo: DatabaseRepository, email_service: EmailService):
        self.db = db_repo
        self.email_service = email_service

    def get_user_dashboard_data(self, user_id: int):
        user = self.db.get_user_by_id(user_id)
        if not user:
            raise ValueError("User not found")
        
        user.orders = self.db.get_orders_for_user(user_id)
        return user

    def register_new_user(self, email: str):
        try:
            new_user = User(id=len(self.db.get_users()) + 1, email=email, is_active=True)
            self.db.save_user(new_user)
            self.email_service.send_welcome_email(email)
            return new_user
        except Exception as e:

            print(f"Error occurred: {e}")
            return None