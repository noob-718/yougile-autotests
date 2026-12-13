"""UI-тесты проектов и задач."""
import uuid
from typing import Generator

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from api.client import YouGileClient
from pages.projects_page import ProjectsPage

pytestmark = pytest.mark.ui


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
) -> Generator[list, None, None]:
    """Удаляет после теста проекты, названия которых добавили в список."""
    titles: list = []
    yield titles
    for title in titles:
        project_id = _find_project_id(api_client, title)
        if project_id:
            api_client.delete_project(project_id)


def test_create_project(
    logged_in_driver: WebDriver, cleanup: list
) -> None:
    """Создание проекта: он появляется в левом меню."""
    title = f"UI проект {uuid.uuid4().hex[:6]}"
    cleanup.append(title)
    page = ProjectsPage(logged_in_driver)
    page.create_project(title)

    assert page.is_project_in_menu(title)


def test_rename_project(
    logged_in_driver: WebDriver, cleanup: list
) -> None:
    """Переименование проекта: новое название в левом меню."""
    old_title = f"UI старый {uuid.uuid4().hex[:6]}"
    new_title = f"UI новый {uuid.uuid4().hex[:6]}"
    cleanup.extend([old_title, new_title])
    page = ProjectsPage(logged_in_driver)
    page.create_project(old_title)
    page.is_project_in_menu(old_title)
    page.rename_project(old_title, new_title)

    assert page.is_project_in_menu(new_title)


def test_create_task(
    logged_in_driver: WebDriver, cleanup: list
) -> None:
    """Создание задачи: карточка видна в колонке доски."""
    title = f"UI проект {uuid.uuid4().hex[:6]}"
    task_title = f"Задача {uuid.uuid4().hex[:6]}"
    cleanup.append(title)
    page = ProjectsPage(logged_in_driver)
    page.create_project(title)
    page.is_project_in_menu(title)
    page.create_task(task_title)

    assert page.is_task_on_board(task_title)
