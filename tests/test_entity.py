import pytest
import allure
from models.entity_dto import (
    EntityRequest,
    EntityResponse,
    AdditionRequest,
)


@allure.feature("Entity API")
@allure.story("Создание сущности")
@allure.title("POST /api/create — успешное создание новой сущности")
def test_create_entity_positive(session, base_url, created_entity):
    with allure.step("Подготавливаем данные для создания сущности"):
        payload = EntityRequest(
            title="Test title",
            verified=True,
            important_numbers=[1, 2, 3],
            addition=AdditionRequest(additional_info="info", additional_number=42),
        ).model_dump(exclude_none=True)

    with allure.step("Отправляем запрос на создание и проверяем ответ"):
        new_id = created_entity(payload)
        assert new_id is not None


@allure.feature("Entity API")
@allure.story("Получение сущности по ID")
@allure.title("GET /api/get/{id} — успешное получение сущности")
def test_get_entity_by_id_positive(session, base_url, created_entity):
    with allure.step("Создаём тестовую сущность"):
        payload = EntityRequest(title="GetById", verified=False).model_dump(
            exclude_none=True
        )
        eid = created_entity(payload)

    with allure.step(f"Получаем сущность по ID={eid}"):
        resp = session.get(f"{base_url}/api/get/{eid}")
        assert resp.status_code == 200, f"GET failed: {resp.status_code} {resp.text}"

    with allure.step("Проверяем тело ответа"):
        data = resp.json()
        entity = EntityResponse.model_validate(data)
        assert entity.id == int(eid)
        assert entity.title == "GetById"


@allure.feature("Entity API")
@allure.story("Получение списка всех сущностей")
@allure.title("GET /api/getAll — успешное получение списка сущностей")
def test_get_all_entities_positive(session, base_url, created_entity):
    with allure.step("Создаём две тестовые сущности"):
        eid1 = created_entity(
            EntityRequest(title="All1", verified=False).model_dump(exclude_none=True)
        )
        eid2 = created_entity(
            EntityRequest(title="All2", verified=False).model_dump(exclude_none=True)
        )

    with allure.step("Отправляем запрос на получение всех сущностей"):
        params = {"page": 1, "perPage": 100}
        resp = session.get(f"{base_url}/api/getAll", params=params)
        assert resp.status_code == 200

    with allure.step("Проверяем, что обе сущности присутствуют в списке"):
        data = resp.json()
        entities = data["entity"]
        ids = [EntityResponse.model_validate(e).id for e in entities]
        assert eid1 in ids and eid2 in ids


@allure.feature("Entity API")
@allure.story("Обновление сущности")
@allure.title("PATCH /api/patch/{id} — успешное обновление сущности")
def test_patch_entity_positive(session, base_url, created_entity):
    with allure.step("Создаём сущность для обновления"):
        payload = EntityRequest(
            title="ToPatch",
            verified=False,
            important_numbers=[1, 2, 3],
            addition=AdditionRequest(additional_info="info", additional_number=42),
        ).model_dump(exclude_none=True)
        eid = created_entity(payload)

    with allure.step(f"Отправляем PATCH-запрос для сущности ID={eid}"):
        patch_payload = EntityRequest(
            title="IsPathed",
            verified=True,
            important_numbers=[1, 2, 3],
            addition=AdditionRequest(additional_info="info", additional_number=42),
        ).model_dump(exclude_none=True)
        resp = session.patch(f"{base_url}/api/patch/{eid}", json=patch_payload)
        assert resp.status_code in (
            200,
            204,
        ), f"Patch failed: {resp.status_code} {resp.text}"

    with allure.step("Проверяем, что изменения применились"):
        resp2 = session.get(f"{base_url}/api/get/{eid}")
        entity_exit = EntityResponse.model_validate(resp2.json())
        assert entity_exit.title == "IsPathed"
        assert entity_exit.verified is True


@allure.feature("Entity API")
@allure.story("Удаление сущности")
@allure.title("DELETE /api/delete/{id} — успешное удаление сущности")
def test_delete_entity_positive(session, base_url, created_entity):
    with allure.step("Создаём тестовую сущность для удаления"):
        payload = EntityRequest(title="ToDelete", verified=False).model_dump(
            exclude_none=True
        )
        eid = created_entity(payload)

    with allure.step(f"Удаляем сущность ID={eid}"):
        resp = session.delete(f"{base_url}/api/delete/{eid}")
        assert resp.status_code in (200, 204)

    with allure.step("Проверяем, что сущность действительно удалена"):
        resp2 = session.get(f"{base_url}/api/get/{eid}")
        assert resp2.status_code != 200
