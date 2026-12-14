"""Фикстуры для UI-тестов."""
from typing import Generator, List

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
def api_client(token: str) -> YouGileClient:
    """API-клиент для подготовки и очистки данных UI-тестов."""
    return YouGileClient(token=token)

def _find_project_id(client: YouGileClient, title: str) -> str:
    """Ищет id проекта по названию через API."""
    response = client.list_projects()
    for project in response.json()["content"]:
        if project["title"] == title:
            return str(project["id"])
    return ""


@pytest.fixture
def cleanup(
    api_client: YouGileClient,
) -> Generator[List[str], None, None]:
    """Удаляет после теста проекты, названия которых добавили в список."""
    titles: List[str] = []
    yield titles
    for title in titles:
        project_id = _find_project_id(api_client, title)
        if project_id:
            api_client.delete_project(project_id)
