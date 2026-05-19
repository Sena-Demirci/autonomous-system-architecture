from .pid import PID

class Stabilizer:
    def __init__(self):
        self.roll_pid = PID(1.0, 0.0, 0.1)
        self.pitch_pid = PID(1.0, 0.0, 0.1)
        self.yaw_pid = PID(1.0, 0.0, 0.1)

    def stabilize(self, data):
        return {
            "roll": self.roll_pid.update(data.roll),
            "pitch": self.pitch_pid.update(data.pitch),
            "yaw": self.yaw_pid.update(data.yaw),
        }