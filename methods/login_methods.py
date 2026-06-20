import allure
import requests
import urls

class LoginMethods:


    @allure.step('Авторизоваться пользователем')
    def login_user(self, login_data):
        response = requests.post(urls.BASE_URL + urls.LOGIN_URL, json=login_data)
        return response

    @allure.step('Выйти из системы')
    def logout_user(self, refresh_token):
        response = requests.post(urls.BASE_URL + urls.LOGOUT_URL, json=refresh_token)
        return response
