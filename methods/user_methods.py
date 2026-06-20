import allure
import requests
import urls

class UserMethods:


    @allure.step('Создать пользователя')
    def create_user(self, user_data):
        response = requests.post(urls.BASE_URL + urls.CREATE_USER_URL, json=user_data)
        return response

    @allure.step('Изменить данные пользователя')
    def edit_user_data(self, user_data, access_token):
        response = requests.patch(urls.BASE_URL + urls.MANAGE_USER_URL, json=user_data, headers={'Authorization': access_token})
        return response

    @allure.step('Удалить пользователя')
    def delete_user(self, access_token):
        response = requests.delete(urls.BASE_URL + urls.MANAGE_USER_URL, headers={'Authorization': access_token})
        return response
