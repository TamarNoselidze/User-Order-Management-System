active_sessions = {}

def legacy_xml_auth(token: str) -> bool:
    """DEPRECATED: Old V1 auth system. TODO: Remove by Q3 2024."""

    if token in active_sessions:
        return True
    return False

def verify_jwt(token: str) -> bool:
    """New V2 Auth system."""
    if not token or not token.startswith("Bearer "):
        return False

    return True

def require_auth(use_legacy=False):
    def decorator(func):
        def wrapper(request, *args, **kwargs):
            token = request.get("headers", {}).get("Authorization", "")
            if use_legacy:
                if not legacy_xml_auth(token):
                    raise Exception("Legacy Auth Failed")
            else:
                if not verify_jwt(token):
                    raise Exception("JWT Auth Failed")
            return func(request, *args, **kwargs)
        return wrapper
    return decorator