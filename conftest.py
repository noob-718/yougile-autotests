"""Общие фикстуры для всех тестов."""
from typing import Generator

import pytest

from api.client import YouGileClient


@pytest.fixture(scope="session")
def token() -> str:
    """Получает новый API-ключ один раз на весь запуск тестов."""
    return YouGileClient().create_api_key()


@pytest.fixture
def client(token: str) -> YouGileClient:
    """Клиент API с авторизацией."""
    return YouGileClient(token=token)


@pytest.fixture
def project_id(client: YouGileClient) -> Generator[str, None, None]:
    """Создаёт проект для теста и удаляет после теста."""
    response = client.create_project({"title": "Автотест проект"})
    created_id: str = response.json()["id"]
    yield created_id
    client.delete_project(created_id)
