class Telemetry:
    def send(self, data):
        print(
            f"Depth: {data.depth} | "
            f"Yaw: {data.yaw} | "
            f"Voltage: {data.voltage}"
        )