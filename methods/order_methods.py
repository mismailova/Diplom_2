import allure
import requests
import urls

class OrderMethods:


    @allure.step('Создать заказ')
    def create_order(self, ingredients_list, access_token):
        response = requests.post(urls.BASE_URL + urls.ORDER_URL, json=ingredients_list, headers={'Authorization': access_token})
        return response

    @allure.step('Получить заказ пользователя')
    def get_user_order(self, access_token):
        response = requests.get(urls.BASE_URL + urls.ORDER_URL, headers={'Authorization': access_token})
        return response
