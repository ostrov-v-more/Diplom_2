import random
import string


class DataHelper:

    @staticmethod
    def random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for _ in range(length))
        return random_string

    @staticmethod
    def generate_user_data():
        user = {
            "email": DataHelper.random_string(10) + "@ya.ru",
            "password": DataHelper.random_string(10),
            "name": DataHelper.random_string(10),
        }
        return user

