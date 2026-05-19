class MissionLogic:
    def __init__(self, state_machine):
        self.state_machine = state_machine

    def update(self, data):
        state = self.state_machine.update(data)

        if state == "SEARCH":
            # TODO: search pattern
            pass

        elif state == "TRACK":
            # TODO: tracking behavior
            pass