"""UI-тесты авторизации."""
from selenium.webdriver.remote.webdriver import WebDriver

import pytest
from config import settings
from pages.login_page import LoginPage
from pages.main_page import MainPage

pytestmark = pytest.mark.ui


def test_login_with_valid_credentials(driver: WebDriver) -> None:
    """Вход по email и паролю открывает рабочее пространство."""
    page = LoginPage(driver)
    page.open()
    page.login(settings.LOGIN, settings.PASSWORD)

    assert page.is_logged_in()


def test_logout(logged_in_driver: WebDriver) -> None:
    """Выход из аккаунта возвращает на страницу входа."""
    MainPage(logged_in_driver).logout()

    assert LoginPage(logged_in_driver).is_login_form_visible()
