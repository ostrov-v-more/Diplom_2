import allure
import pytest
from api.burger_api import BurgerApi
from constants.constants import TEST_ORDER
from constants.response_message import DeleteUser
from helpers.data_helper import DataHelper


@pytest.fixture
def burger_api():
    return BurgerApi()


@pytest.fixture
def delete_user_after_test(burger_api):
    create_responses = []
    yield create_responses.append
    with allure.step(f"Удаляем тестовых юзеров"):
        for response in create_responses:
            token = response.json().get("accessToken")
            resp = burger_api.delete_user(token)
            assert 202 == resp.status_code and DeleteUser.SUCCESS == resp.json()


@pytest.fixture
def new_user(burger_api, delete_user_after_test):
    with allure.step("создаем нового юзера с уникальным именем, паролем и почтой"):
        email, password, name = DataHelper.generate_user_data().values()
        with allure.step(f"Создаем юзера Email: {email}"):
            response = burger_api.create_user(email, password, name)
            delete_user_after_test(response)
            assert 200 == response.status_code
        return {
            "data": {"email": email, "password": password, "name": name,},
            "token": response.json().get("accessToken")
        }


@pytest.fixture
def new_order(burger_api, new_user):
    token = new_user["token"]
    response = burger_api.create_order(ingredients=TEST_ORDER, token=token)
    print("!!!_new_order", response.text)
    return response
