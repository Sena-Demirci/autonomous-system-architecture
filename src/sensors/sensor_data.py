class SensorData:
    def __init__(self):
        # Orientation
        self.roll = 0.0
        self.pitch = 0.0
        self.yaw = 0.0

        # Position
        self.lat = 0.0
        self.lon = 0.0
        self.depth = 0.0

        # Environment
        self.temperature = 0.0

        # System
        self.voltage = 0.0
        self.leak_detected = False