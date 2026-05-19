import random
from .sensor_data import SensorData

class FakeSensor:
    def read(self):
        data = SensorData()
        data.roll = random.uniform(-1, 1)
        data.pitch = random.uniform(-1, 1)
        data.yaw = random.uniform(0, 360)
        data.depth = random.uniform(0, 5)

        return data