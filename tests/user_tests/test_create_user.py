import allure
import pytest
import data

class TestCreateUser:


    @allure.title('Успешное создание пользователя')
    @allure.description('Создается новый пользователь с уникальными данными')

    def test_create_user_success(self, user, delete_created_user):
        user_data = data.generate_user_data()
        response = user.create_user(user_data)
        access_token = response.json().get('accessToken')
        delete_created_user.append(access_token)

        assert response.status_code == 200 and response.json()['success'] == True, (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']}"
        )

    @allure.step('Создание пользователя с существующими данными')
    @allure.description('Ошибка при создании пользователя с существующими данными')

    def test_create_existing_user_error(self, user, create_one_user):
        user_data = {
            'email': create_one_user['email'],
            'password': create_one_user['password'],
            'name': create_one_user['name']
        }
        response = user.create_user(user_data)

        assert response.status_code == 403 and response.json()['success'] == False, (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']}"
        )

    @allure.step('Создание пользователя без обязательного параметра')
    @allure.description('Ошибка при создании пользователя без обязательного параметра')
    @pytest.mark.parametrize('user_data', [
        data.generate_user_data_no_email(),
        data.generate_user_data_no_password(),
        data.generate_user_data_no_name()
    ])

    def test_create_user_without_required_data_fail(self, user, user_data):
        response = user.create_user(user_data)

        assert response.status_code == 403 and response.json()['message'] == data.CREATE_USER_WITH_REQUIRED_DATA_ERROR, (
            f"Ожидался статус 403 и в теле {data.CREATE_USER_WITH_REQUIRED_DATA_ERROR}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['message']}"
        )
