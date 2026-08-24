import pytest

from src.dive.event import Event


@pytest.fixture
def event():
    e = Event("Bad från bryggan")
    return e
