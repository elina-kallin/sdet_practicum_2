import os
import pytest
import requests

BASE_URL = "http://localhost:8080"


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    yield s
    s.close()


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
