from rest_framework.exceptions import APIException

class AuthFailed(APIException):
  status_code = 401
  default_detail = 'Authentication Failed'
  default_code = 'auth_failed'