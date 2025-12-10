import allure
import requests

from utils.api_client import APIClient
from utils.helpers import assert_status_code


@allure.epic('Authorization')
@allure.feature('Authentication via password')
@allure.story("Успешный вход")
@allure.title('Успешная авторизация с валидными данными (устаревший метод)')
@allure.description('Авторизация через /login')
def test_login_success(get_valid_credentials):
    client = APIClient()
    login, password = get_valid_credentials
    response = client.login(login, password)
    assert_status_code(response, 200)


@allure.epic('Authorization')
@allure.feature('Authentication via password')
@allure.story("Неуспешный вход")
@allure.title('Неуспешная авторизация с невалидным паролем')
@allure.description('Авторизация через /login')
def test_login_failed(get_invalid_credentials):
    client = APIClient()
    login, password = get_invalid_credentials
    response = client.login(login, password)
    assert_status_code(response, 403)


@allure.epic('Authorization')
@allure.feature('Authentication via password v2')
@allure.story("Успешный вход")
@allure.title('Успешная авторизация с валидными данными v2')
@allure.description('Авторизация через /v2/login')
def test_login_v2_success(get_valid_credentials):
    client = APIClient()
    login, password = get_valid_credentials
    response = client.login_v2(login, password)
    assert_status_code(response, 200)


@allure.epic('Authorization')
@allure.feature('Authentication via password v2')
@allure.story("Неуспешный вход")
@allure.title('Неуспешная авторизация с невалидным паролем v2')
@allure.description('Авторизация через /v2/login')
def test_login_v2_failed(get_invalid_credentials):
    client = APIClient()
    login, password = get_invalid_credentials
    response = client.login_v2(login, password)
    assert_status_code(response, 403)
