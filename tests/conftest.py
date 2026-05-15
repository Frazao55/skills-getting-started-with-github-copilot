import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


INITIAL_ACTIVITIES = copy.deepcopy(activities)


def restore_activities_state() -> None:
    activities.clear()
    activities.update(copy.deepcopy(INITIAL_ACTIVITIES))


@pytest.fixture(autouse=True)
def reset_activities_state():
    restore_activities_state()
    yield
    restore_activities_state()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)