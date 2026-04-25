from auth import require_auth
from services import UserService, EmailService
from db import DatabaseRepository


db_repo = DatabaseRepository()
email_service = EmailService()
user_service = UserService(db_repo, email_service)

# --- V1 LEGACY ROUTES ---

@require_auth(use_legacy=True)
def get_dashboard_v1(request):
    """
    Returns user data in XML format. 
    Depends on legacy session state.
    """
    user_id = request.get("user_id")
    user = user_service.get_user_dashboard_data(user_id)
    return f"<user><id>{user.id}</id><email>{user.email}</email></user>"

# --- V2 ROUTES ---

@require_auth(use_legacy=False)
def get_all_user_reports_v2(request):
    """
    Admin route to get all users and their orders.
    """
    users = db_repo.get_users()
    report = []
    
    for user in users:
        orders = db_repo.get_orders_for_user(user.id)
        report.append({
            "email": user.email,
            "order_count": len(orders)
        })
    return report

@require_auth(use_legacy=False)
def create_user_v2(request):
    email = request.get("body", {}).get("email")
    new_user = user_service.register_new_user(email)
    if new_user:
        return {"status": "success", "user_id": new_user.id}
    return {"status": "error", "message": "Failed to create user"}, 500