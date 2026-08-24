import pytest

from src.dive.member_service import MemberService


# Integration test: testar hur flera enheter arbetar tillsammans
# Mocka inte, använd riktiga klasser i stället

@pytest.mark.integration
def test_register_new_member__integration(event):
    ms = MemberService()

    event.register_new_member('Lukas', ms)

    assert 'Lukas' in event.participants
    assert 'Lukas' in ms.get_member_list()

