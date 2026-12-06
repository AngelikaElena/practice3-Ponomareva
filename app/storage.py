from typing import Dict
from .models import RequestModel
import uuid
from datetime import datetime

requests_db: Dict[str, RequestModel] = {}

def create_request(sku: str, quantity: int, status: str) -> RequestModel:
    req_id = str(uuid.uuid4())
    print(f"Создана заявка с ID: {req_id}")
    req = RequestModel(
        id=req_id,
        sku=sku,
        quantity=quantity,
        status=status,
        created_at=datetime.utcnow().isoformat()
    )
    requests_db[req_id] = req
    return req

def get_request(req_id: str) -> RequestModel | None:
    return requests_db.get(req_id)