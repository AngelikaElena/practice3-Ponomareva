import httpx
import os
from .models import AvailabilityResponse

WAREHOUSE_BASE_URL = os.getenv("WAREHOUSE_BASE_URL", "http://localhost:8080")
TIMEOUT = float(os.getenv("WAREHOUSE_TIMEOUT", "2.0"))

async def check_availability(sku: str, quantity: int) -> AvailabilityResponse:
    url = f"{WAREHOUSE_BASE_URL}/v1/parts/{sku}/availability"
    params = {"quantity": quantity}
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT) as client:
            resp = await client.get(url, params=params)

            if resp.status_code == 200:
                data = resp.json()
                return AvailabilityResponse(
                    sku=data["sku"],
                    quantity=data["quantity"],
                    available=data["available"],
                    status="ok"
                )
            elif resp.status_code == 404:
                return AvailabilityResponse(sku=sku, quantity=quantity,
                    available=None, status="error", message="Артикул не найден")
            elif resp.status_code == 400:
                return AvailabilityResponse(sku=sku, quantity=quantity,
                    available=None, status="error", message="Некорректный запрос")
            elif resp.status_code == 503:
                return AvailabilityResponse(sku=sku, quantity=quantity,
                    available=None, status="unknown", message="Склад временно недоступен")
            else:
                return AvailabilityResponse(sku=sku, quantity=quantity,
                    available=None, status="error",
                    message=f"Неожиданный ответ склада: {resp.status_code}")
    except httpx.TimeoutException:
        return AvailabilityResponse(sku=sku, quantity=quantity,
            available=None, status="unknown", message="Склад не ответил вовремя")
    except httpx.RequestError as e:
        return AvailabilityResponse(sku=sku, quantity=quantity,
            available=None, status="error", message=f"Ошибка соединения: {e}")