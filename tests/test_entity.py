import pytest
from models.entity_dto import (
    EntityRequest,
    EntityResponse,
    AdditionRequest,
)


def test_create_entity_positive(session, base_url, created_entity):
    payload = EntityRequest(
        title="Test title",
        verified=True,
        important_numbers=[1, 2, 3],
        addition=AdditionRequest(additional_info="info", additional_number=42),
    ).model_dump(exclude_none=True)

    new_id = created_entity(payload)
    assert new_id is not None


def test_get_entity_by_id_positive(session, base_url, created_entity):
    payload = EntityRequest(title="GetById", verified=False).model_dump(
        exclude_none=True
    )
    eid = created_entity(payload)

    resp = session.get(f"{base_url}/api/get/{eid}")
    assert resp.status_code == 200, f"GET failed: {resp.status_code} {resp.text}"

    data = resp.json()
    entity = EntityResponse.model_validate(data)
    assert entity.id == int(eid)
    assert entity.title == "GetById"


def test_get_all_entities_positive(session, base_url, created_entity):
    eid1 = created_entity(
        EntityRequest(title="All1", verified=False).model_dump(exclude_none=True)
    )
    eid2 = created_entity(
        EntityRequest(title="All2", verified=False).model_dump(exclude_none=True)
    )

    eid1_exist = False
    eid2_exist = False

    params = {"page": 1, "perPage": 100}
    resp = session.get(f"{base_url}/api/getAll", params=params)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, dict)
    assert "entity" in data.keys()
    entities = data["entity"]
    assert isinstance(entities, list)
    for e in entities:
        entity = EntityResponse.model_validate(e)
        if entity.id == eid1:
            eid1_exist = True
        if entity.id == eid2:
            eid2_exist = True

    assert eid2_exist and eid1_exist


def test_patch_entity_positive(session, base_url, created_entity):
    payload = EntityRequest(
        title="ToPatch",
        verified=False,
        important_numbers=[1, 2, 3],
        addition=AdditionRequest(additional_info="info", additional_number=42),
    ).model_dump(exclude_none=True)
    eid = created_entity(payload)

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

    resp2 = session.get(f"{base_url}/api/get/{eid}")
    assert resp2.status_code == 200
    entity_exit = EntityResponse.model_validate(resp2.json())
    assert entity_exit.title == "IsPathed"
    assert entity_exit.verified is True


def test_delete_entity_positive(session, base_url, created_entity):
    payload = EntityRequest(title="ToDelete", verified=False).model_dump(
        exclude_none=True
    )
    eid = created_entity(payload)

    resp = session.delete(f"{base_url}/api/delete/{eid}")
    assert resp.status_code in (200, 204)

    resp2 = session.get(f"{base_url}/api/get/{eid}")
    assert resp2.status_code != 200
