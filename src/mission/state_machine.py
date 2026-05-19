class MissionStateMachine:
    def __init__(self):
        self.state = "INIT"

    def update(self, data):
        if self.state == "INIT":
            self.state = "SEARCH"

        elif self.state == "SEARCH":
            if data.target_detected:
                self.state = "TRACK"

        elif self.state == "TRACK":
            # TODO: tracking logic
            pass

        return self.state