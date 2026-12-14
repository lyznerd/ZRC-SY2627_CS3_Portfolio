from abc import ABC, abstractmethod


class Sensor(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_reading(self):
        pass


class PHSensor(Sensor):
    def __init__(self, name):
        super().__init__(name)

    def get_reading(self):
        return "7.2 pH"


class TempSensor(Sensor):
    def __init__(self, name):
        super().__init__(name)

    def get_reading(self):
        return "24.5°C"


sensors = [PHSensor("pH Sensor"), TempSensor("Temperature Sensor")]

for sensor in sensors:
    print(f"{sensor.name}: {sensor.get_reading()}")
