import pytest
import allure
from models.entity_dto import (
    EntityRequest,
    EntityResponse,
    AdditionRequest,
)


@allure.feature("Entity API")
@allure.story("Создание сущности")
@allure.title("Проверка успешного создания новой сущности")
@allure.description(
    "Создаю сущность и проверяю, что вернулся статус 200 и айдишник созданной сущности не пустой"
)
def test_create_entity_positive(entity):
    with allure.step("Проверяем, что созданная сущность имеет айдишник"):
        assert entity is not None


@allure.feature("Entity API")
@allure.story("Получение сущности по ID")
@allure.title("GET /api/get/{id} — успешное получение сущности")
@allure.description(
    "Создаю сущность, получаю ее и проверяю, что id олученной сущности равен id созданной сущности"
)
def test_get_entity_by_id_positive(entity, api_client):
    with allure.step("Создаём тестовую сущность"):
        entity_id = entity
        entity = api_client.get(entity_id)
        entity_model = EntityResponse.model_validate(entity)
        assert entity_model.id == entity_id


@allure.feature("Entity API")
@allure.story("Получение списка всех сущностей")
@allure.title("GET /api/getAll — успешное получение списка сущностей")
@allure.description(
    "Создаю несколько сущностей, получаю их айдишники, преобразую в множество. ПОсле получаею все сущности, "
    "их айдишники так же преобразую в множество и проверяю, является ли одно подмножеством другого"
)
def test_get_all_entities_positive(many_entities, api_client):
    with allure.step("Создаём несколько сущностей"):
        entity_ids = set(many_entities)
        entities = api_client.get_all()
        assert isinstance(entities, dict)
        assert "entity" in entities
        all_entities = entities["entity"]
        response_ids = {EntityResponse.model_validate(ent).id for ent in all_entities}

        assert entity_ids.issubset(response_ids)


@allure.feature("Entity API")
@allure.story("Обновление сущности")
@allure.title("PATCH /api/patch/{id} — успешное обновление сущности")
def test_patch_entity_positive(api_client, entity):
    entity_id = entity
    new_entity = EntityRequest(
        addition=AdditionRequest(additional_info="поменяли инфо", additional_number=0),
        title="Обновилось",
        verified=True,
        important_numbers=[1, 1, 1, 1],
    ).model_dump(exclude_none=True)
    patch_data = {"title": "Обновилось", "verified": True}
    api_client.patch(entity_id, new_entity)

    data = api_client.get(entity_id)
    entity_obj = EntityResponse.model_validate(data)
    assert entity_obj.title == "Обновилось"
    assert entity_obj.verified is True


@allure.feature("Entity API")
@allure.story("Удаление сущности")
@allure.title("DELETE /api/delete/{id} — успешное удаление сущности")
def test_delete_entity_positive(entity, api_client):
    entity_id = entity
    api_client.delete(entity_id)

    try:
        data = api_client.get(entity_id)
        pytest.fail(
            f"Сущность {data} с айдишником {entity_id} все еще существует в данном контексте"
        )
    except Exception:
        pass
