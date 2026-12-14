"""Общие фикстуры для всех тестов."""
from typing import Generator
from faker import Faker
import pytest

from api.client import YouGileClient

fake = Faker("ru_RU")
@pytest.fixture(scope="session")
def token() -> Generator[str, None, None]:
    """Создаёт один API-ключ на запуск тестов и удаляет его в конце."""
    key = YouGileClient().create_api_key()
    yield key
    YouGileClient().delete_api_key(key)


@pytest.fixture
def client(token: str) -> YouGileClient:
    """Клиент API с авторизацией."""
    return YouGileClient(token=token)


@pytest.fixture
def project_id(client: YouGileClient) -> Generator[str, None, None]:
    """Создаёт проект для теста и удаляет после теста."""
    title = fake.text(max_nb_chars=10)
    response = client.create_project({"title": f"{title}"})
    created_id: str = response.json()["id"]
    yield created_id, title
    client.delete_project(created_id)
