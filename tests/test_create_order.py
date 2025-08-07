import allure
import pytest
from constants.constants import ValidIngredient, InvalidIngredient
from constants.response_message import CreateOrder


class TestCreateOrder:

    @allure.title("Успешное создание заказа")
    @pytest.mark.parametrize(
        "ingredients_list",
        [
            [ValidIngredient.bun_1, ValidIngredient.bun_2],
        ]
    )
    @pytest.mark.parametrize(
        "get_token",
        [
            "token",
            "none_token"
        ]
    )
    def test_create_order_success(
            self, burger_api, new_user, ingredients_list, get_token
    ):
        token = new_user.get(get_token)
        response = burger_api.create_order(ingredients=ingredients_list, token=token)
        assert 200 == response.status_code and CreateOrder.SUCCESS_KEY == list(response.json().keys())

    @allure.title("Создание заказа без передачи списка ингредиентов")
    @pytest.mark.parametrize(
        "get_token",
        [
            "token",
            "none_token"
        ]
    )
    def test_create_order_without_ingredients(
            self, burger_api, new_user, get_token
    ):
        token = new_user.get(get_token)
        response = burger_api.create_order(ingredients=[], token=token)
        assert 400 == response.status_code and CreateOrder.UNSUCCESS == response.json()

    @allure.title("Создание заказа с невалидными ингредиентами")
    def test_create_order_error(self, burger_api):
        response = burger_api.create_order(
            ingredients=[InvalidIngredient.ingredient_2, InvalidIngredient.ingredient_1]
        )
        assert 500 == response.status_code
