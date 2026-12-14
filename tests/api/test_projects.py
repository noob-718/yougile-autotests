"""API-тесты для работы с проектами."""
from typing import Dict

import allure
import pytest

from api.client import YouGileClient

NON_EXISTENT_ID: str = "00000000-0000-0000-0000-000000000000"

@pytest.mark.api
@allure.story("Управление проектами")
@allure.title("Создание проекта возвращает 201 и id")
def test_create_project(client: YouGileClient) -> None:
    """Создание проекта возвращает 201 и id."""
    with allure.step("Отправить запрос на создание проекта"):
        response = client.create_project({"title": "Автотест создание"})
        project_id = response.json().get("id")

    try:
        with allure.step("Проверить код ответа 201 и наличие id"):
            assert response.status_code == 201
            assert project_id
    finally:
        if project_id:
            with allure.step("Удалить созданный проект"):
                client.delete_project(project_id)

@pytest.mark.api
@allure.story("Управление проектами")
@allure.title("Получение проекта по ID возвращает 200 и название")
def test_get_project_by_id(client: YouGileClient, project_id: str) -> None:
    """Получение проекта по ID возвращает 200 и название."""
    proid, title = project_id
    with allure.step("Запросить проект по ID"):
        response = client.get_project(proid)

    with allure.step("Проверить код ответа 200 и название проекта"):
        assert response.status_code == 200
        assert response.json()["title"] == title

@pytest.mark.api
@allure.story("Управление проектами")
@allure.title("Изменение названия проекта возвращает 200")
def test_update_project_title(
    client: YouGileClient, project_id: str
) -> None:
    """Изменение названия проекта возвращает 200 и новое название."""
    proid, title = project_id
    with allure.step("Изменить название проекта"):
        update_response = client.update_project(
            proid, {"title": "Автотест изменён"}
        )

    with allure.step("Запросить проект после изменения"):
        get_response = client.get_project(proid)

    with allure.step("Проверить код ответа 200 и новое название"):
        assert update_response.status_code == 200
        assert get_response.json()["title"] == "Автотест изменён"

@pytest.mark.api
@allure.story("Авторизация")
@allure.title("Создание проекта без токена возвращает 401")
def test_create_project_without_token() -> None:
    """Создание проекта без токена возвращает 401."""
    with allure.step("Отправить запрос на создание без токена"):
        response = YouGileClient().create_project(
            {"title": "Без токена"}, auth=False
        )

    with allure.step("Проверить код ответа 401"):
        assert response.status_code == 401

@pytest.mark.api
@allure.story("Валидация данных")
@allure.title("Создание проекта с пустым названием возвращает 400")
@pytest.mark.parametrize(
    "payload", [{"title": ""}], ids=["empty_title"]
)
def test_create_project_invalid_data(
    client: YouGileClient, payload: Dict[str, str]
) -> None:
    """Создание проекта с пустым названием возвращает 400."""
    with allure.step("Отправить запрос с пустым названием"):
        response = client.create_project(payload)

    with allure.step("Проверить код ответа 400"):
        assert response.status_code == 400


@allure.story("Управление проектами")
@allure.title("Получение несуществующего проекта возвращает 404")
def test_get_project_not_found(client: YouGileClient) -> None:
    """Получение несуществующего проекта возвращает 404."""
    with allure.step("Запросить проект с несуществующим ID"):
        response = client.get_project(NON_EXISTENT_ID)

    with allure.step("Проверить код ответа 404"):
        assert response.status_code == 404
