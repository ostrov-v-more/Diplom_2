import requests
import allure
from constants.constants import BASE_URL


class BurgerApi:
    base_url = BASE_URL

    @allure.step("Дергаем ручку создания пользователя")
    def create_user(
            self, email: str = None, password: str = None, name: str = None, payload: dict[str, str] = None
    ):
        url = f"{self.base_url}/auth/register"
        if not payload:
            payload = {
                "email": email,
                "password": password,
                "name": name,
            }
            payload = {k: v for k, v in payload.items() if v is not None}
        response = requests.post(url=url, data=payload)
        return response

    @allure.step("Дергаем ручку удаления пользователя")
    def delete_user(self, token: str = None):
        url = f"{self.base_url}/auth/user/"
        response = requests.delete(url=url, headers={"Authorization": token})
        return response

    @allure.step("Дергаем ручку логина юзера")
    def login_user(
            self, email: str = None, password: str = None, payload: dict[str, str] = None
    ):
        url = f"{self.base_url}/auth/login"
        if not payload:
            payload = {
                "email": email,
                "password": password,
            }
            payload = {k: v for k, v in payload.items() if v is not None}
        response = requests.post(url=url, json=payload)
        return response

    @allure.step("Дергаем ручку изменения данных юзера")
    def patch_user(self, email: str = None, name: str = None, token: str = None):
        url = f"{self.base_url}/auth/user/"
        payload = {
            "email": email,
            "name": name,
        }
        payload = {k: v for k, v in payload.items() if v is not None}
        response = requests.patch(url=url, headers={"Authorization": token}, data=payload)
        return response

    @allure.step("Дергаем ручку создания заказа")
    def create_order(self, ingredients: list = None, token: str = None,):
        url = f"{self.base_url}/orders"
        payload = {
            "ingredients": ingredients
        }
        payload = {k: v for k, v in payload.items() if v is not None}
        response = requests.post(url=url, headers={"Authorization": token}, json=payload)
        return response

    @allure.step("Дергаем ручку получения заказа")
    def get_order(self, token: str = None,):
        url = f"{self.base_url}/orders"
        response = requests.get(url=url, headers={"Authorization": token})
        return response
