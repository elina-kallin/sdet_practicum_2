from typing import Any, Dict, Optional
import requests

from models.entity_dto import EntityResponse


class APIClient:

    def __init__(
        self,
        base_url,
        session: Optional[requests.Session] = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _ready_url(self, endpoint):
        return f"{self.base_url}/api/{endpoint}"

    def create(self, data: dict):
        response = self.session.post(self._ready_url("create"), json=data)
        assert (
            response.status_code == 200
        ), f"Создание сущности провалено: {response.status_code} {response.text}"

        entity_id = response.text.strip().strip('"')
        try:
            return int(entity_id)
        except ValueError:
            return entity_id

    def get(self, entity_id, status=200):
        response = self.session.get(self._ready_url(f"get/{entity_id}"))
        assert (
            response.status_code == status
        ), f"Получение сущности по ID провалено: {response.status_code} {response.text}"
        data = response.json()
        return EntityResponse.model_validate(data)

    def get_all(self, page: int = 1, per_page: int = 100):
        params = {"page": page, "perPage": per_page}
        response = self.session.get(self._ready_url("getAll/"), params=params)
        assert (
            response.status_code == 200
        ), f"Получение всех сущностей провалено: {response.status_code} {response.text}"
        data = response.json()
        entities = [EntityResponse.model_validate(entity) for entity in data["entity"]]
        return {"entity": entities}

    def patch(self, entity_id, new_entity: dict):
        response = self.session.patch(
            self._ready_url(f"patch/{entity_id}"), json=new_entity
        )
        assert (
            response.status_code == 204
        ), f"Обновление сущности провалено: {response.status_code} {response.text}"
        if response.status_code == 204 or not response.text:
            return None
        return EntityResponse.model_validate(response.json())

    def delete(self, entity_id, status=204):
        response = self.session.delete(self._ready_url(f"delete/{entity_id}"))
        assert (
            response.status_code == status
        ), f"Удаление сущности провалено: {response.status_code} {response.text}"
