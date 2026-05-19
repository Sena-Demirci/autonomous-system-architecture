class MotorMixer:
    def mix(self, roll, pitch, yaw, depth):
        motors = [
            depth + yaw + roll,
            depth - yaw - roll,
            depth + yaw - pitch,
            depth - yaw + pitch
        ]

        return [max(min(m, 1), -1) for m in motors]