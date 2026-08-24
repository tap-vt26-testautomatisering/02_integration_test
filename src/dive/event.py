class Event:
    def __init__(self, name):
        self.participants = []
        self.name = name

    """
    Registrera en ny medlem i klubben och på aktuellt event
    :param name Medlemmens namn
    :param ms MemberService
    """
    def register_new_member(self, name, ms):
        self.participants.append(name)
        ms.register_new_member(name)

    pass
