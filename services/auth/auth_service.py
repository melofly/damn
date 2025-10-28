from services.auth.helpers.auth_helper import AuthHelpers
from services.auth.helpers.user_helper import UserHelper
from utils.utils import ApiUtils


class AuthService:
    SERVICE_URL = "http://127.0.0.1:8000"

    def __init__(self, api_utils: ApiUtils):
        self._api_utils = api_utils

        self.auth_helper = AuthHelpers(self._api_utils)
        self.user_helper = UserHelper(self._api_utils)