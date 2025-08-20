from pydantic import BaseModel

from pydantic import BaseModel
from typing import List, Optional

class Attraction_Model(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    opening_hours: Optional[str] = None
    lat: float
    lon: float