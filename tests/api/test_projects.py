"""API-тесты для работы с проектами."""
from typing import Dict

import pytest

from api.client import YouGileClient

NON_EXISTENT_ID: str = "00000000-0000-0000-0000-000000000000"


def test_create_project(client: YouGileClient) -> None:
    """Создание проекта возвращает 201 и id."""
    response = client.create_project({"title": "Автотест создание"})
    project_id = response.json().get("id")

    try:
        assert response.status_code == 201
        assert project_id
    finally:
        if project_id:
            client.delete_project(project_id)


def test_get_project_by_id(client: YouGileClient, project_id: str) -> None:
    """Получение проекта по ID возвращает 200 и название."""
    response = client.get_project(project_id)

    assert response.status_code == 200
    assert response.json()["title"] == "Автотест проект"


def test_update_project_title(client: YouGileClient, project_id: str) -> None:
    """Изменение названия проекта возвращает 200 и новое название."""
    update_response = client.update_project(
        project_id, {"title": "Автотест изменён"}
    )
    get_response = client.get_project(project_id)

    assert update_response.status_code == 200
    assert get_response.json()["title"] == "Автотест изменён"


def test_create_project_without_token() -> None:
    """Создание проекта без токена возвращает 401."""
    response = YouGileClient().create_project(
        {"title": "Без токена"}, auth=False
    )

    assert response.status_code == 401


@pytest.mark.parametrize(
    "payload", [{"title": ""}], ids=["empty_title"]
)
def test_create_project_invalid_data(
    client: YouGileClient, payload: Dict[str, str]
) -> None:
    """Создание проекта с пустым названием возвращает 400."""
    response = client.create_project(payload)

    assert response.status_code == 400


def test_get_project_not_found(client: YouGileClient) -> None:
    """Получение несуществующего проекта возвращает 404."""
    response = client.get_project(NON_EXISTENT_ID)

    assert response.status_code == 404
