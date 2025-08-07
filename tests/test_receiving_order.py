import allure

from constants.constants import TEST_ORDER
from constants.response_message import GetOrder


class TestReceivingOrder:

    @allure.title("Получение заказа авторизованным пользователем")
    def test_get_order_with_authorization(self, burger_api, new_user, new_order):
        token = new_user["token"]
        response = burger_api.get_order(token=token)
        assert 200 == response.status_code and TEST_ORDER == response.json()["orders"][0]["ingredients"]

    @allure.title("Получение заказа не авторизованным пользователем")
    def test_get_order_without_authorization(self, burger_api):
        response = burger_api.get_order()
        assert 401 == response.status_code and GetOrder.UNSUCCESS == response.json()
