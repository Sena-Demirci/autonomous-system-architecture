class SensorInterface:
    def __init__(self):
        pass

    def read(self):
        raise NotImplementedError(
            "Real sensor integration required"
        )