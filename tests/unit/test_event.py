import pytest

from src.dive.event import Event
from src.dive.member_service import MemberService

class FakeMemberService:
    def __init__(self):
        self.register_called = False

    def register_new_member(self, name):
        self.register_called = True


@pytest.fixture
def event():
    e = Event("Bad från bryggan")
    return e

# Strategi:
# skapa ett event-objekt
# skapa fake/mock
# anropa register_new_member
# kontrollera att den registrerat medlem på eventet
# kontrollera att den anropar rätt metod i MS

def test_register_new_member__fake(event):
    fakeMs = FakeMemberService()

    event.register_new_member('Kalle', fakeMs)

    assert 'Kalle' in event.participants
    assert fakeMs.register_called == True


def test_register_new_member__mock(event, mocker):
    mockMs = mocker.Mock(spec=MemberService)

    event.register_new_member('Kajsa', mockMs)

    assert 'Kajsa' in event.participants
    assert mockMs.register_new_member.called
    mockMs.register_new_member.assert_called_with('Kajsa')
