import allure
import data

class TestCreateOrder:


    @allure.title('Успешное создание  заказа с авторизацией')
    @allure.description('Создается новый заказ для авторизованного пользователя')

    def test_create_order_with_authorization_success(self, new_order, get_ingredient_list_for_order, create_one_user):
        access_token = create_one_user['access_token']
        response = new_order.create_order(get_ingredient_list_for_order, access_token)

        assert response.status_code == 200 and response.json()['success'] is True, (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']}"
        )


    @allure.title('Успешное создание  заказа без авторизации')
    @allure.description('Создается новый заказ для неавторизованного пользователя')

    def test_create_order_with_no_authorization_success(self, new_order, get_ingredient_list_for_order):
        access_token = ''
        response = new_order.create_order(get_ingredient_list_for_order, access_token)

        assert response.status_code == 200 and response.json()['success'] is True, (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']}"
        )

    @allure.title('Успешное создание  заказа с ингредиентами')
    @allure.description('При создании заказа с ингредиентами ингредиенты возвращаются в ответе')

    def test_create_order_with_no_ingredients_success(self, new_order, get_ingredient_list_for_order, create_one_user):
        access_token = create_one_user['access_token']
        response = new_order.create_order(get_ingredient_list_for_order, access_token)
        response_body = response.json()

        sent_ingredient_ids = get_ingredient_list_for_order['ingredients']
        returned_ingredient_ids = [item['_id'] for item in response_body['order']['ingredients']]

        assert (
                response.status_code == 200
                and response_body['success'] is True
                and sorted(sent_ingredient_ids) == sorted(returned_ingredient_ids)
        ), (
            f"Ожидался статус 200 и в теле {data.SUCCESS_STATUS} и ingredients={sent_ingredient_ids}, "
            f"получено: статус {response.status_code} и в теле success: {response_body['success']}, "
            f"ingredients={returned_ingredient_ids}"
        )

    @allure.title('Создание заказа без ингредиентов')
    @allure.description('При создании заказа без ингредиентов возвращается ошибка')

    def test_create_order_with_no_ingredients_fail(self, new_order):
        access_token = ''
        ingredients_list = {'ingredients': []}
        response = new_order.create_order(ingredients_list, access_token)

        assert (
            response.status_code == 400
            and response.json()['success'] is False
            and response.json()['message'] == data.CRATE_ORDER_WITHOUT_INGREDIENT_ERROR
        ), (
            f"Ожидался статус 400 и в теле {data.FAILURE_STATUS} и message: {data.CRATE_ORDER_WITHOUT_INGREDIENT_ERROR}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']} и message: {response.json()['message']}"
        )

    @allure.title('Создание заказа с несуществующими ингредиентами')
    @allure.description('При создании заказа с несуществующими ингредиентами возвращается ошибка')

    def test_create_order_with_no_ingredients_fail(self, new_order):
        access_token = ''
        ingredients_list = data.NONEXISTENT_INGREDIENT_LIST
        response = new_order.create_order(ingredients_list, access_token)

        assert (
                response.status_code == 400
                and response.json()['success'] is False
                and response.json()['message'] == data.CRATE_ORDER_WITH_NONEXISTENT_INGREDIENT_ERROR
        ), (
            f"Ожидался статус 400 и в теле {data.FAILURE_STATUS} и message: {data.CRATE_ORDER_WITH_NONEXISTENT_INGREDIENT_ERROR}, "
            f"получено: статус {response.status_code} и в теле success: {response.json()['success']} и message: {response.json()['message']}"
        )
