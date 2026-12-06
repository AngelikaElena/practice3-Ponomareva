from pydantic import BaseModel
from typing import Optional

class AvailabilityCheckRequest(BaseModel):
    sku: str
    quantity: int

class AvailabilityResponse(BaseModel):
    sku: str
    quantity: int
    available: Optional[bool] = None
    status: str          # "ok", "unknown", "error"
    message: Optional[str] = None

class RequestModel(BaseModel):
    id: str
    sku: str
    quantity: int
    status: str
    created_at: str