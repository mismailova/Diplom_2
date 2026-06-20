import pytest
import requests

import data
import random
from methods.login_methods import LoginMethods
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods
from methods.ingredients_methods import IngredientsMethods


@pytest.fixture()
def user():
    user = UserMethods()
    return user

@pytest.fixture()
def new_order():
    new_order = OrderMethods()
    return new_order

@pytest.fixture()
def delete_created_user():
    access_token_list = []
    yield access_token_list
    for access_token in access_token_list:
        UserMethods().delete_user(access_token)

@pytest.fixture()
def create_one_user():
    user_data = data.generate_user_data()
    response = UserMethods().create_user(user_data)
    yield {
        'access_token': response.json().get('accessToken'),
        'refresh_token': response.json().get('refreshToken'),
        'email': response.json()['user']['email'],
        'name': response.json()['user']['name'],
        'password': user_data['password']
    }
    UserMethods().delete_user(response.json().get('accessToken'))

@pytest.fixture()
def get_ingredient_list_for_order():
    response = IngredientsMethods().get_ingredients_data()
    ingredients = response.json()['data']
    ids = [item['_id'] for item in ingredients]
    body = {
        "ingredients": random.sample(ids, 3)
    }
    return body

@pytest.fixture()
def logout():
    refresh_token_list = []
    yield refresh_token_list
    response = LoginMethods().logout_user(refresh_token_list[0])

