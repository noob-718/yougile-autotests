"""Фикстуры для UI-тестов."""
from typing import Generator

import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from config import settings
from pages.login_page import LoginPage
from api.client import YouGileClient


@pytest.fixture
def driver() -> Generator[WebDriver, None, None]:
    """Запускает Chrome с русским интерфейсом и закрывает после теста."""
    options = webdriver.ChromeOptions()
    options.add_argument("--lang=ru")
    options.add_experimental_option(
        "prefs", {"intl.accept_languages": "ru,ru_RU"}
    )
    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


@pytest.fixture
def logged_in_driver(driver: WebDriver) -> WebDriver:
    """Браузер, в котором уже выполнен вход."""
    page = LoginPage(driver)
    page.open()
    page.login(settings.LOGIN, settings.PASSWORD)
    page.is_logged_in()
    return driver


@pytest.fixture(scope="session")
def api_client() -> Generator[YouGileClient, None, None]:
    """API-клиент для подготовки и очистки данных UI-тестов.

    Ключ создаётся один раз на сессию и удаляется в конце.
    """
    key = YouGileClient().create_api_key()
    client = YouGileClient(token=key)
    yield client
    client.delete_api_key(key)
