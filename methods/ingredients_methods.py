import allure
import requests
import urls

class IngredientsMethods:


    @allure.step('Получить данные об ингредиентах')
    def get_ingredients_data(self):
        response = requests.get(urls.BASE_URL + urls.INGREDIENT_URL)
        return response
