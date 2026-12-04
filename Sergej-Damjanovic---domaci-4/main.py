from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Hotel API")

# --- Modeli ---
class PriceRequest(BaseModel):
    nights: int = Field(ge=1, le=365, description="Broj noćenja (1-365)")
    price_per_night: float = Field(gt=0, description="Cijena po noći")
    discount: float = Field(default=0.0, ge=0.0, le=1.0, description="Popust 0.0-1.0")

class PriceResponse(BaseModel):
    total: float
    currency: str = "EUR"

class RoomCheckRequest(BaseModel):
    room_type: str = Field(min_length=1, max_length=50)
    date: str

class RoomCheckResponse(BaseModel):
    available: bool
    message: str

# --- Endpoint 1: Kalkulacija cijene ---
@app.post("/price", response_model=PriceResponse)
def calculate_price(req: PriceRequest):
    total = req.nights * req.price_per_night * (1 - req.discount)
    return PriceResponse(total=round(total, 2))

# --- Endpoint 2: Provjera sobe ---
@app.post("/check-room", response_model=RoomCheckResponse)
def check_room(req: RoomCheckRequest):
    if req.room_type.lower() == "suite":
        raise HTTPException(status_code=400, detail="Suite sobe su trenutno nedostupne")
    
    return RoomCheckResponse(
        available=True, 
        message=f"Soba tipa '{req.room_type}' je dostupna za {req.date}"
    )

@app.get("/health")
def health_check():
    return {"status": "ok"}
