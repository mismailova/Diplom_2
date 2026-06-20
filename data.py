from helpers import generate_random_string


# Функции для генерации различных пользовательских данных

def generate_user_data():
    return {
        "email": f'{generate_random_string(8)}@{generate_random_string(5)}.com',
        "password": generate_random_string(8),
        "name": generate_random_string(8)
    }

def generate_user_data_no_password():
    return {
        "email": f'{generate_random_string(8)}@{generate_random_string(5)}.com',
        "name": generate_random_string(8)
    }

def generate_user_data_no_name():
    return {
        "email": f'{generate_random_string(8)}@{generate_random_string(5)}.com',
        "password": generate_random_string(8),
    }
def generate_user_data_no_email():
    return {
        "password": generate_random_string(8),
        "name": generate_random_string(8)
    }

def get_ingredients_for_order():
    ingredient_list = []

SUCCESS_STATUS = f'success: True'
FAILURE_STATUS = f'success: False'

CREATE_USER_WITH_REQUIRED_DATA_ERROR = "Email, password and name are required fields"
LOGIN_WITH_INCORRECT_CREDENTIALS_ERROR = "email or password are incorrect"
WITHOUT_AUTHORIZATION_ERROR = "You should be authorised"
CRATE_ORDER_WITHOUT_INGREDIENT_ERROR = "Ingredient ids must be provided"
CRATE_ORDER_WITH_NONEXISTENT_INGREDIENT_ERROR = "One or more ids provided are incorrect"

NONEXISTENT_INGREDIENT_LIST = {
    "ingredients": ['61c0c5a71d1f82001bdaaa11']
}

