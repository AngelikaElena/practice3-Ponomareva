from fastapi import FastAPI
import time

app = FastAPI()

@app.get("/v1/parts/{sku}/availability")
async def check(sku: str, quantity: int):
    # Имитируем медленный ответ (задержка 5 секунд)
    time.sleep(5) 
    return {"sku": sku, "quantity": quantity, "available": True}