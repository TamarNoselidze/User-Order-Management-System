from models import User, Order

USERS_TABLE = [
    User(id=1, email="alice@example.com", is_active=True),
    User(id=2, email="bob@example.com", is_active=True)
]

ORDERS_TABLE = [
    Order(id=101, user_id=1, total_amount=50.0, status="paid"),
    Order(id=102, user_id=1, total_amount=25.0, status="pending"),
    Order(id=103, user_id=2, total_amount=100.0, status="shipped")
]

class DatabaseRepository:
    def get_users(self):
        return USERS_TABLE

    def get_user_by_id(self, user_id: int):
        for user in USERS_TABLE:
            if user.id == user_id:
                return user
        return None

    def get_orders_for_user(self, user_id: int):
        return [order for order in ORDERS_TABLE if order.user_id == user_id]
        
    def save_user(self, user: User):
        #   save
        USERS_TABLE.append(user)