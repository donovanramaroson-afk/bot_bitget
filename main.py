import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

class TvPayload(BaseModel):
    secret: str
    symbol: str
    side: str
    amount: float

@app.post("/tv")
async def tv(payload: TvPayload):
    if payload.secret != WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Secret invalide")
    return {"message": "Ordre reçu", "data": payload.model_dump()}

@app.get("/health")
async def health():
    return {"status": "ok"}

