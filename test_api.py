from services import UserService, EmailService
from db import DatabaseRepository

def test_get_user_dashboard():
    # Setup
    db = DatabaseRepository()
    email = EmailService()
    svc = UserService(db, email)
    
    # Execute
    user = svc.get_user_dashboard_data(1)
    
    assert user.email == "alice@example.com"
    assert len(user.orders) == 2

