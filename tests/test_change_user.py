import allure

from constants.response_message import ChangeUser
from helpers.data_helper import DataHelper


class TestChangeUser:

    @allure.title("Изменение имени с валидным токеном")
    def test_change_user_name_with_authorization(self, burger_api, new_user):
        token = new_user["token"]
        _, _, name = DataHelper.generate_user_data().values()
        email, _, _ = new_user["data"].values()
        response = burger_api.patch_user(name=name, token=token)
        assert 200 == response.status_code \
               and email == response.json().get("user").get("email") \
               and name == response.json().get("user").get("name")

    @allure.title("Изменение почты с валидным токеном")
    def test_change_user_data_with_authorization(self, burger_api, new_user):
        token = new_user["token"]
        email, _, _ = DataHelper.generate_user_data().values()
        _, _, name = new_user["data"].values()
        response = burger_api.patch_user(email=email, token=token)
        assert 200 == response.status_code \
               and email == response.json().get("user").get("email") \
               and name == response.json().get("user").get("name")

    @allure.title("Изменение имени с невалидным токеном")
    def test_change_user_data_without_authorization(self, burger_api, new_user):
        _, _, name = DataHelper.generate_user_data().values()
        email, _, _ = new_user["data"].values()
        response = burger_api.patch_user(name=name)
        assert 401 == response.status_code and ChangeUser.UNSUCCESS == response.json()

    @allure.title("Изменение почты с невалидным токеном")
    def test_change_user_data_without_authorization(self, burger_api, new_user):
        email, _, _ = DataHelper.generate_user_data().values()
        _, _, name = new_user["data"].values()
        response = burger_api.patch_user(email=email)
        assert 401 == response.status_code and ChangeUser.UNSUCCESS == response.json()
