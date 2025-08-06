import allure
import pytest
from constants.constants import ValidIngredient, InvalidIngredient


class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    @pytest.mark.parametrize(
        "ingredients_list, expected_status_code",
        [
            ([ValidIngredient.bun_1, ValidIngredient.bun_2], 200),
            ([InvalidIngredient.ingredient_2, InvalidIngredient.ingredient_1], 500),
            ([], 400),
        ]
    )
    def test_create_order_with_authorization(
            self, burger_api, new_user, ingredients_list, expected_status_code
    ):
        token = new_user["token"]
        response = burger_api.create_order(ingredients=ingredients_list, token=token)
        assert expected_status_code == response.status_code

    @allure.title("Создание заказа не авторизованным пользователем")
    @pytest.mark.parametrize(
        "ingredients_list, expected_status_code",
        [
            ([ValidIngredient.bun_1, ValidIngredient.bun_2], 200),
            ([InvalidIngredient.ingredient_2, InvalidIngredient.ingredient_1], 500),
            ([], 400),
        ]
    )
    def test_create_order_without_authorization(
            self, burger_api, ingredients_list, expected_status_code
    ):
        response = burger_api.create_order(ingredients=ingredients_list)
        assert expected_status_code == response.status_code
