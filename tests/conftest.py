import allure
import pytest


@pytest.fixture
@allure.title('Подготовка тестовых данных')
@allure.step('Валидные логин и пароль')
def get_valid_credentials():
    return 'testatr0207251', '123456'

@pytest.fixture
@allure.title('Подготовка тестовых данных')
@allure.step('Невалидные логин и пароль')
def get_invalid_credentials():
    return 'testatr0207251', '123456789'