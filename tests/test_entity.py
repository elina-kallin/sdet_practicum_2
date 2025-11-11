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
    "Создаю сущность и проверяю, что вернулся статус 200, так же проверяю соответствие значений полей"
)
def test_create_entity_positive(api_client):
    with allure.step("Проверяем, что созданная сущность имеет айдишник"):
        entity = EntityRequest(
            addition=AdditionRequest(
                additional_info="поменяли инфо", additional_number=0
            ),
            title="Обновилось",
            verified=True,
            important_numbers=[1, 1, 1, 1],
        ).model_dump(exclude_none=True)
        entity_id = api_client.create(entity)
        assert entity_id is not None, "ID сущности не может быть None"

        with allure.step("Получаем созданную сущность и сверяем поля"):
            created = api_client.get(entity_id)
            assert (
                created.id == entity_id
            ), "Айдишники созданной и полученной сущностей не совпадают"
            assert (
                created.title == entity["title"]
            ), "title созданной сущности не совпадает с title полученной"
            assert (
                created.verified == entity["verified"]
            ), "Статус верификации у полученной и созданной сущностей не совпадают"

            assert (
                created.addition.additional_info
                == entity["addition"]["additional_info"]
            ), "additional_info и полученной сущностей не совпадает"
            assert (
                created.addition.additional_number
                == entity["addition"]["additional_number"]
            ), "additional_number полученной и созданной сущносетй не совпадают"

            assert (
                created.important_numbers == entity["important_numbers"]
            ), "Масств important_numbers полученной и созданной сущностей не совпадают"


@allure.feature("Entity API")
@allure.story("Получение сущности по ID")
@allure.title("GET /api/get/{id} — успешное получение сущности")
@allure.description("проверяю, что id олученной сущности равен id созданной сущности")
def test_get_entity_by_id_positive(entity, api_client):
    with allure.step("Создаём тестовую сущность"):
        get_entity = api_client.get(entity)
        assert (
            get_entity.id == entity
        ), "ID полученной сущности не совпадает с ожидаемым"


@allure.feature("Entity API")
@allure.story("Получение списка всех сущностей")
@allure.title("GET /api/getAll — успешное получение списка сущностей")
@allure.description(
    "Создаю несколько сущностей, получаю их айдишники, преобразую в множество. ПОсле получаею все сущности, "
    "их айдишники так же преобразую в множество и проверяю, является ли одно подмножеством другого"
)
def test_get_all_entities_positive(many_entities, api_client):
    with allure.step("Создаём несколько сущностей"):
        entities = api_client.get_all()
        all_entities = entities["entity"]
        response_ids = [entity.id for entity in all_entities]

        assert all(
            eid in response_ids for eid in many_entities
        ), f"Не все id из {many_entities} найдены в ответе API {response_ids}"


@allure.feature("Entity API")
@allure.story("Обновление сущности")
@allure.title("PATCH /api/patch/{id} — успешное обновление сущности")
def test_patch_entity_positive(api_client, entity):
    new_entity = EntityRequest(
        addition=AdditionRequest(additional_info="поменяли инфо", additional_number=0),
        title="Обновилось",
        verified=True,
        important_numbers=[1, 1, 1, 1],
    ).model_dump(exclude_none=True)

    api_client.patch(entity, new_entity)

    entity_obj = api_client.get(entity)
    assert (
        entity_obj.title == new_entity["title"]
    ), "title обновленной сущности не совпадает с title начальной сущности"
    assert (
        entity_obj.verified == new_entity["verified"]
    ), "verified обновленной сущности не совпадает с verified начальной сущности"


@allure.feature("Entity API")
@allure.story("Удаление сущности")
@allure.title("DELETE /api/delete/{id} — успешное удаление сущности")
def test_delete_entity_positive(entity, api_client):
    api_client.delete(entity)
    api_client.get(entity, 500)
