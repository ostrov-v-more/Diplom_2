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

    @allure.title("Создаем юзера используя существующую пароль или имя")
    @pytest.mark.parametrize(
        "param",
        [
            "password",
            "name",
        ]
    )
    def test_create_user_with_existing_name_or_password(
            self, burger_api, new_user, delete_user_after_test, param,
    ):
        param_dict = DataHelper.generate_user_data()
        param_dict[param] = new_user["data"][param]

        with allure.step(f"Создаем нового юзера : {param_dict}"):
            response = burger_api.create_user(payload=param_dict)
            delete_user_after_test(response)
            print("response", response.json())
            assert 200 == response.status_code and \
                   {'email': param_dict["email"], 'name': param_dict["name"]} == response.json()["user"]


    @allure.title("Создаем юзера используя существующую почту")
    def test_create_user_with_existing_param(
            self, burger_api, new_user, delete_user_after_test,
    ):
        param_dict = DataHelper.generate_user_data()
        param_dict["email"] = new_user["data"]["email"]
        with allure.step(f"Создаем нового юзера : {param_dict}"):
            response = burger_api.create_user(payload=param_dict)
            print(response.json())
            assert 403 == response.status_code and CreateUser.EXIST_EMAIL == response.json()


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
