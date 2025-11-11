import os
import pytest
import requests
from dotenv import load_dotenv

from models.entity_dto import AdditionRequest, EntityRequest
from utils.api_client import APIClient

load_dotenv()


@pytest.fixture(scope="session")
def base_url():
    url = os.getenv("BASE_URL")
    if not url:
        pytest.fail("BASE_URL does not exists in .env")
    return url.rstrip("/")


@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    yield s
    s.close()


@pytest.fixture(scope="session")
def api_client(session, base_url):
    client = APIClient(base_url, session)
    yield client


@pytest.fixture
def entity(api_client):
    entity = EntityRequest(
        addition=AdditionRequest(additional_info="some info", additional_number=2),
        title="EntityFixture",
        verified=True,
        important_numbers=[1, 2, 3, 4, 5],
    ).model_dump(exclude_none=True)
    entity_id = api_client.create(entity)
    try:
        yield entity_id
    finally:
        try:
            api_client.delete(entity_id)
        except Exception:
            pass


@pytest.fixture
def many_entities(api_client, request):
    # по умолчанию 3, можно параметризовать через request.param
    number = request.param if hasattr(request, "param") else 3
    entity_ids = []
    try:
        for num in range(number):
            payload = EntityRequest(
                addition=AdditionRequest(
                    additional_info="some info", additional_number=num
                ),
                title=f"Entity number {num}",
                verified=True,
                important_numbers=[1, 2, 3, 4, 5, num],
            ).model_dump(exclude_none=True)
            eid = api_client.create(payload)
            entity_ids.append(eid)
        yield entity_ids
    finally:
        for eid in entity_ids:
            try:
                api_client.delete(eid)
            except Exception:
                pass


@pytest.fixture
def created_entity(session, base_url):
    created_ids = []

    def _create(payload: dict):
        resp = session.post(f"{base_url}/api/create", json=payload)
        assert resp.status_code == 200, f"Create failed: {resp.status_code} {resp.text}"
        new_id = resp.text.strip().strip('"')
        try:
            new_id_int = int(new_id)
        except Exception:
            new_id_int = new_id
        created_ids.append(new_id_int)
        return new_id_int

    yield _create

    for eid in created_ids:
        try:
            session.delete(f"{base_url}/api/delete/{eid}")
        except Exception:
            pass
