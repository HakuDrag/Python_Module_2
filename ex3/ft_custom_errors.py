class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown Plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown Water error") -> None:
        GardenError.__init__(self, message)


