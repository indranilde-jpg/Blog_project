from .models import User
from .exceptions import AuthFailed
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

def token_required(func):
    def wrapper(request, *args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
        else:
            token = request.headers.get("Token")

        if not token:
            raise AuthFailed("Token missing")

        user = None
        user_id = None
        try:
            payload = RefreshToken(token)
            payload.check_exp()
            user_id = payload.get("user_id")
            user = User.objects.filter(id=user_id, token=token).first()
        except Exception:
            pass
        if user is None:
            try:
                payload = AccessToken(token)
                payload.check_exp()
                user_id = payload.get("user_id")
                user = User.objects.filter(id=user_id).first()
            except Exception:
                raise AuthFailed("Invalid or expired token")

        if not user:
            raise AuthFailed("Unauthorized user")

        request.user = user
        return func(request, *args, **kwargs)

    return wrapper
