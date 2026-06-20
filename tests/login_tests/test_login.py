import allure
import data
from methods.login_methods import LoginMethods


class TestLoginUser:


    @allure.title('Успешная авторизация пользователя')
    @allure.description('Существующий пользователь может авторизоваться')

    def test_login_success(self, create_one_user, logout):
        user = LoginMethods()
        user_data = {
            'email': create_one_user['email'],
            'password': create_one_user['password']
        }
        response = user.login_user(user_data)
        refresh_token = response.json()['refreshToken']
        logout.append(refresh_token)

        assert response.status_code == 200 and response.json()['success'] == True, (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']}"
        )

    @allure.step('Логин с неверным логином и паролем')
    @allure.description('Ошибка при авторизации по неверному логину и паролю')
    def test_login_with_incorrect_credentials_fail(self):
        user = LoginMethods()
        user_data = data.generate_user_data_no_name()
        response = user.login_user(user_data)

        assert response.status_code == 401 and response.json()['message'] == data.LOGIN_WITH_INCORRECT_CREDENTIALS_ERROR, (
            f"Ожидался статус 401 и в теле message: {data.LOGIN_WITH_INCORRECT_CREDENTIALS_ERROR}, "
            f"получено: статус {response.status_code} и в теле message: {response.json()['message']}"
        )
