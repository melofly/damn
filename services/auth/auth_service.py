from services.auth.helpers.auth_helper import AuthHelpers
from services.auth.helpers.user_helper import UserHelper
from services.auth.models.login.login_request import LoginRequest
from services.auth.models.login.success_login_response import SuccessResponseLogin
from services.auth.models.register.register_request import RegisterRequest
from services.auth.models.register.success_response_register import SuccessResponseRegister
from services.auth.models.users_me.success_response_me import SuccessResponseMe
from utils.utils import ApiUtils


class AuthService:
    SERVICE_URL = "http://127.0.0.1:8000"

    def __init__(self, api_utils: ApiUtils):
        self._api_utils = api_utils

        self.auth_helper = AuthHelpers(self._api_utils)
        self.user_helper = UserHelper(self._api_utils)

    def register_user(self, register_req: RegisterRequest) -> SuccessResponseRegister:
        response = self.auth_helper.post_register(data=register_req.model_dump_json())
        return SuccessResponseRegister(**response.json())

    def login_user(self, login_req: LoginRequest) -> SuccessResponseLogin:
        response = self.auth_helper.post_login(data=login_req.model_dump_json())
        return SuccessResponseLogin(**response.json())

    def check_me(self) -> SuccessResponseMe:
        response = self.user_helper.get_me()
        return SuccessResponseMe(**response.json())