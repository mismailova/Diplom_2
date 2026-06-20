import allure
import pytest
import data


class TestEditUserData:

    @allure.title('Изменение данных пользователя с авторизацией')
    @allure.description('При наличии авторизации изменение данных успешно выполняется')
    @pytest.mark.parametrize('param', ['email', 'name'])

    def test_edit_user_data_with_authorization_success(self, user, create_one_user, param):
        access_token = create_one_user['access_token']
        new_value = f"1{create_one_user[param]}"
        new_user_data = {param: new_value}
        edit_user_data_response = user.edit_user_data(new_user_data, access_token)
        response_body = edit_user_data_response.json()

        assert (
                edit_user_data_response.status_code == 200
                and response_body['success'] is True
                and response_body['user'][param] == new_value
        ),(
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS} и {param}={new_value}, "
            f"получено: статус {edit_user_data_response.status_code} и в теле success: {response_body['success']} и {param}={response_body['user'][param]}"
        )

    @allure.title('Изменение данных пользователя без авторизации')
    @allure.description('При отсутствии авторизации изменение данных возвращает ошибку')
    @pytest.mark.parametrize('param', ['email', 'name'])

    def test_edit_user_data_no_authorization_fail(self, user, create_one_user, param):
        access_token = ''
        new_value = f"1{create_one_user[param]}"
        new_user_data = {param: new_value}
        edit_user_data_response = user.edit_user_data(new_user_data, access_token)
        response_body = edit_user_data_response.json()

        assert (
                edit_user_data_response.status_code == 401
                and response_body['success'] is False
                and response_body['message'] == data.WITHOUT_AUTHORIZATION_ERROR
        ), (
            f"Ожидался статус 401 и в теле {data.FAILURE_STATUS} и message: {data.WITHOUT_AUTHORIZATION_ERROR}, "
            f"получено: статус {edit_user_data_response.status_code} и в теле success: {response_body['success']} и message: {response_body['message']}"
        )
