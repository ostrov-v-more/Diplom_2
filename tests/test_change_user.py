import allure
import pytest

from constants.response_message import ChangeUser
from helpers.data_helper import DataHelper


class TestChangeUser:

    @allure.title("Изменение имени или почты с валидным токеном")
    @pytest.mark.parametrize(
        "changeable_param",
        [
            "email",
            "name"
        ]
    )
    def test_change_user_data_with_authorization(self, burger_api, new_user, changeable_param):
        token = new_user["token"]
        if changeable_param == "email":
            email, _, _ = DataHelper.generate_user_data().values()
            _, _, name = new_user["data"].values()
            response = burger_api.patch_user(email=email, token=token)
        else:
            _, _, name = DataHelper.generate_user_data().values()
            email, _, _ = new_user["data"].values()
            response = burger_api.patch_user(name=name, token=token)

        assert 200 == response.status_code \
               and email == response.json().get("user").get("email") \
               and name == response.json().get("user").get("name")

    @allure.title("Изменение имени или почты с невалидным токеном")
    @pytest.mark.parametrize(
        "changeable_param",
        [
            "email",
            "name"
        ]
    )
    def test_change_user_data_without_authorization(self, burger_api, new_user, changeable_param):
        if changeable_param == "email":
            email, _, _ = DataHelper.generate_user_data().values()
            _, _, name = new_user["data"].values()
            response = burger_api.patch_user(email=email)
        else:
            _, _, name = DataHelper.generate_user_data().values()
            email, _, _ = new_user["data"].values()
            response = burger_api.patch_user(name=name)
        assert 401 == response.status_code and ChangeUser.UNSUCCESS == response.json()
