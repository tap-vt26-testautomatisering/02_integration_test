class MemberService:
    def __init__(self):
        self.member_list = []

    """
    Registrera en ny medlem i klubben
    :param name Medlemmens namn
    """
    def register_new_member(self, name):
        self.member_list.append(name)


    def get_member_list(self):
        return self.member_list

