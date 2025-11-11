from typing import Any, Dict, Optional
import requests


class APIClient:
    def __init__(self, base_url, session):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _ready_url(self, endpoint):
        return f"{self.base_url}/api/{endpoint}"

    def create(self, data: dict):
        response = self.session.post(self._ready_url("create"), json=data)
        assert (
            response.status_code == 200
        ), f"Создание сущности провалено: {response.status_code} {response.text}"
        entity_id = response.text.strip().strip('"')
        return entity_id

    def get(self, entity_id):
        response = self.session.get(self._ready_url(f"get/{entity_id}"))
        assert (
            response.status_code == 200
        ), f"Получение сущности по ID провалено: {response.status_code} {response.text}"
        return response.json()

    def get_all(self, params):
        response = self.session.get(self._ready_url("getAll/"), params=params)
        assert (
            response.status_code == 200
        ), f"Получение всех сущностей провалено: {response.status_code} {response.text}"
        return response.json()

    def patch(self, entity_id, new_entity: dict):
        response = self.session.patch(
            self._ready_url(f"patch/{entity_id}"), json=new_entity
        )
        assert (
            response.status_code == 204
        ), f"Обновсление сущности: {response.status_code} {response.text}"
        return response.json()

    def delete(self, entity_id):
        response = self.session.delete(self._ready_url(f"delete/{entity_id}"))
        assert (
            response.status_code == 204
        ), f"Удавление сущности провалено: {response.status_code} {response.text}"
        return response.json()
