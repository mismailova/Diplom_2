import allure
import data

class TestGetOrder:

    @allure.title('Получение заказов авторизованного пользователя')
    @allure.description('Получение заказов авторизованного пользователя')

    def test_get_authorized_user_orders_success(self, new_order, create_one_user):
        access_token = create_one_user['access_token']
        response = new_order.get_user_order(access_token)

        assert response.status_code == 200 and response.json()['success'] is True, (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']}"
        )

    @allure.title('Получение заказов неавторизованного пользователя')
    @allure.description('Получение заказов неавторизованного пользователя возвращает ошибку')

    def test_get_unauthorized_user_orders_fail(self, new_order):
        access_token = ''
        response = new_order.get_user_order(access_token)

        assert (
                response.status_code == 401
                and response.json()['success'] is False
                and response.json()['message'] == data.WITHOUT_AUTHORIZATION_ERROR
        ), (
            f"Ожидался статус 401 и в теле {data.FAILURE_STATUS} и message: {data.WITHOUT_AUTHORIZATION_ERROR}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']} и message: {response.json()['message']}"
        )
