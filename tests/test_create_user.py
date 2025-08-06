import allure
import pytest

from constants.response_message import CreateUser
from helpers.data_helper import DataHelper


class TestCreateUser:

    @allure.title("Создаем нового юзера с уникальным именем, паролем и почтой")
    def test_create_unique_user(self, burger_api, delete_user_after_test):
        email, password, name = DataHelper.generate_user_data().values()
        with allure.step(f"Создаем юзера Email: {email}"):
            response = burger_api.create_user(email, password, name)
            delete_user_after_test(response)
            assert 200 == response.status_code \
                   and email == response.json().get("user").get("email") \
                   and name == response.json().get("user").get("name")

    @allure.title("Создаем юзера используя существующую почту или пароль или имя")
    @pytest.mark.parametrize(
        "param, expected_status_code",
        [
            ("email", 403),
            ("password", 200),
            ("name", 200),
        ]
    )
    def test_create_user_with_existing_param(
            self, burger_api, new_user, delete_user_after_test,
            param, expected_status_code,
    ):
        param_dict = DataHelper.generate_user_data()
        param_dict[param] = new_user["data"][param]

        with allure.step(f"Создаем нового юзера : {param_dict}"):
            response = burger_api.create_user(payload=param_dict)
            if expected_status_code == 200:
                delete_user_after_test(response)
            assert expected_status_code == response.status_code

    @allure.title("Создаем юзера без почты или пароль или имя")
    @pytest.mark.parametrize(
        "email, password, name",
        [
            (DataHelper.random_string(10) + "@ya.ru", DataHelper.random_string(10), None),
            (DataHelper.random_string(10) + "@ya.ru", None, DataHelper.random_string(10)),
            (None, DataHelper.random_string(10), DataHelper.random_string(10)),
        ]
    )
    def test_create_user_without_required_fields(
            self, burger_api, email, password, name
    ):
        with allure.step(f"Создаем нового юзера Email/Пароль/Имя: {email}/{password}/{name}"):
            response = burger_api.create_user(email, password, name)
            assert 403 == response.status_code and CreateUser.UNSUCCESS == response.json()
