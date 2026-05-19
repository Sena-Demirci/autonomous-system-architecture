import time

class Watchdog:
    def __init__(self, timeout=1.0):
        self.timeout = timeout
        self.last_kick = time.time()

    def kick(self):
        self.last_kick = time.time()

    def expired(self):
        return (time.time() - self.last_kick) > self.timeout