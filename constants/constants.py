BASE_URL = "https://stellarburgers.nomoreparties.site/api"


class ValidIngredient:
    bun_1 = "61c0c5a71d1f82001bdaaa6d"
    bun_2 = "61c0c5a71d1f82001bdaaa6c"
    sauce_1 = "61c0c5a71d1f82001bdaaa75"
    sauce_2 = "61c0c5a71d1f82001bdaaa73"
    meat_1 = "61c0c5a71d1f82001bdaaa6f"


class InvalidIngredient:
    ingredient_1 = "61c0c5a71d1f82001bdaba60",
    ingredient_2 = "61c0c5a55d1f82001bdvvv6c"


TEST_ORDER = [ValidIngredient.bun_1, ValidIngredient.bun_2, ValidIngredient.sauce_1,]
