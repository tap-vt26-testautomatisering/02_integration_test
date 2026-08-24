import pytest

from src.dive.event import Event
from src.dive.member_service import MemberService

# Unit test: testar varje enhet separat


class FakeMemberService:
    def __init__(self):
        self.register_called = False

    def register_new_member(self, name):
        self.register_called = True



# Strategi:
# skapa ett event-objekt
# skapa fake/mock
# anropa register_new_member
# kontrollera att den registrerat medlem på eventet
# kontrollera att den anropar rätt metod i MS

@pytest.mark.unit
def test_register_new_member__fake(event):
    fake_ms = FakeMemberService()

    event.register_new_member('Kalle', fake_ms)

    assert 'Kalle' in event.participants
    assert fake_ms.register_called == True


@pytest.mark.unit
def test_register_new_member__mock(event, mocker):
    mock_ms = mocker.Mock(spec=MemberService)

    event.register_new_member('Kajsa', mock_ms)

    assert 'Kajsa' in event.participants
    assert mock_ms.register_new_member.called
    mock_ms.register_new_member.assert_called_with('Kajsa')
