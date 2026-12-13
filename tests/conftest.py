
import pytest

from fastapi.testclient import TestClient
from app.main import app, get_session


@pytest.fixture(scope="session", autouse=True)
def load_model():
    get_session()


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
