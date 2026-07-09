from pydantic import BaseModel

class MobileInput(BaseModel):
    brand: str
    model: str
    storage: int
    ram: int
    battery_health: int
    condition: str
    pta_status: str
    jailbreak: str