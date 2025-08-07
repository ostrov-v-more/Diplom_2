import allure
import pytest

from constants.response_message import LoginUser
from helpers.data_helper import DataHelper


class TestLoginUser:

    @allure.title("Логинимся существующим юзером")
    def test_login_existing_user(self, burger_api, new_user):
        response = burger_api.login_user(payload=new_user["data"])
        assert 200 == response.status_code and LoginUser.SUCCESS_KEY == list(response.json().keys())

    @allure.title("Логинимся юзером используя несуществующую почту или пароль")
    @pytest.mark.parametrize(
        "param, expected_status_code",
        [
            ("email", 403),
            ("password", 403),
        ]
    )
    def test_login_with_incorrect_param(self, burger_api, new_user, param, expected_status_code):
        param_dict = new_user["data"]
        param_dict[param] = DataHelper.random_string(10)
        response = burger_api.login_user(payload=param_dict)
        assert 401 == response.status_code and LoginUser.UNSUCCESS == response.json()

