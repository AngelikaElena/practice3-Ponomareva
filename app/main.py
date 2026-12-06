from fastapi import FastAPI, HTTPException
from .models import AvailabilityCheckRequest, AvailabilityResponse, RequestModel
from .warehouse import check_availability
from .storage import create_request, get_request

app = FastAPI(title="Request Service")

@app.post("/api/check-availability", response_model=AvailabilityResponse)
async def check_availability_endpoint(req: AvailabilityCheckRequest):
    result = await check_availability(req.sku, req.quantity)
    # сохраняем заявку для последующего просмотра
    create_request(req.sku, req.quantity, result.status)
    return result

@app.get("/api/requests/{request_id}", response_model=RequestModel)
async def get_request_endpoint(request_id: str):
    req = get_request(request_id)
    if not req:
        raise HTTPException(status_code=404, detail="Заявка не найдена")
    return req

# Предварительно подготовленная заявка (для проверки просмотра)
@app.on_event("startup")
async def startup_event():
    create_request("P-42", 3, "ok")

@app.get("/")
async def root():
    return {"message": "Сервис заявок работает. Перейдите на /docs для тестирования"}