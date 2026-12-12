"""Клиент для работы с REST API YouGile."""
from typing import Any, Dict, Optional

import requests

from config import settings


class YouGileClient:
    """Обёртка над запросами к API YouGile."""

    def __init__(self, token: Optional[str] = None) -> None:
        self.base_url: str = settings.BASE_URL
        self.token: Optional[str] = token

    def _headers(self, auth: bool = True) -> Dict[str, str]:
        """Возвращает заголовки запроса."""
        headers: Dict[str, str] = {"Content-Type": "application/json"}
        if auth and self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def create_api_key(self) -> str:
        """Получает новый API-ключ по логину, паролю и ID компании."""
        response = requests.post(
            f"{self.base_url}/auth/keys",
            json={
                "login": settings.LOGIN,
                "password": settings.PASSWORD,
                "companyId": settings.COMPANY_ID,
            },
            timeout=settings.TIMEOUT,
        )
        response.raise_for_status()
        return str(response.json()["key"])

    def delete_api_key(self, key: str) -> None:
        """Удаляет API-ключ, чтобы не упереться в лимит в 30 ключей."""
        requests.delete(
            f"{self.base_url}/auth/keys/{key}",
            timeout=settings.TIMEOUT,
        )

    def get_companies(self, login: str, password: str) -> requests.Response:
        """Возвращает список компаний пользователя."""
        return requests.post(
            f"{self.base_url}/auth/companies",
            json={"login": login, "password": password},
            timeout=settings.TIMEOUT,
        )

    def create_project(
        self, payload: Dict[str, Any], auth: bool = True
    ) -> requests.Response:
        """Создаёт проект."""
        return requests.post(
            f"{self.base_url}/projects",
            json=payload,
            headers=self._headers(auth),
            timeout=settings.TIMEOUT,
        )

    def get_project(self, project_id: str) -> requests.Response:
        """Возвращает проект по ID."""
        return requests.get(
            f"{self.base_url}/projects/{project_id}",
            headers=self._headers(),
            timeout=settings.TIMEOUT,
        )

    def update_project(
        self, project_id: str, payload: Dict[str, Any]
    ) -> requests.Response:
        """Изменяет проект."""
        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json=payload,
            headers=self._headers(),
            timeout=settings.TIMEOUT,
        )

    def delete_project(self, project_id: str) -> requests.Response:
        """Удаляет проект (в YouGile через признак deleted)."""
        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json={"deleted": True},
            headers=self._headers(),
            timeout=settings.TIMEOUT,
        )

    def list_projects(self) -> requests.Response:
        """Возвращает список проектов компании."""
        return requests.get(
            f"{self.base_url}/projects",
            headers=self._headers(),
            timeout=settings.TIMEOUT,
        )
