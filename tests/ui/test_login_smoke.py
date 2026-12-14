"""UI-тесты авторизации."""
import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config import settings
from pages.login_page import LoginPage
from pages.main_page import MainPage

@pytest.mark.ui
@allure.story("Авторизация")
@allure.title("Вход по email и паролю открывает рабочее пространство")
def test_login_with_valid_credentials(driver: WebDriver) -> None:
    """Вход по email и паролю открывает рабочее пространство."""
    page = LoginPage(driver)

    with allure.step("Открыть страницу входа"):
        page.open()

    with allure.step("Ввести логин и пароль и войти"):
        page.login(settings.LOGIN, settings.PASSWORD)

    with allure.step("Проверить, что вход выполнен"):
        assert page.is_logged_in()

@pytest.mark.ui
@allure.story("Авторизация")
@allure.title("Выход из аккаунта возвращает на страницу входа")
def test_logout(logged_in_driver: WebDriver) -> None:
    """Выход из аккаунта возвращает на страницу входа."""
    with allure.step("Выйти из аккаунта"):
        MainPage(logged_in_driver).logout()

    with allure.step("Проверить, что видна форма входа"):
        assert LoginPage(logged_in_driver).is_login_form_visible()
