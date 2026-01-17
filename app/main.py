from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .db import SessionLocal, engine
from .models import Address
from .schemas import AddressCreate, AddressOut
from .services import create_address, get_all_addresses, delete_address
from .distance import is_within_distance

Address.metadata.create_all(bind=engine)

app = FastAPI(title="Address Book API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/address", response_model=AddressOut)
def add_address(data: AddressCreate, db: Session = Depends(get_db)):
    return create_address(db, data)

@app.get("/address", response_model=list[AddressOut])
def list_addresses(db: Session = Depends(get_db)):
    return get_all_addresses(db)

@app.delete("/address/{address_id}")
def remove_address(address_id: int, db: Session = Depends(get_db)):
    address = delete_address(db, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"message": "Address deleted successfully"}

@app.get("/address/nearby", response_model=list[AddressOut])
def nearby_addresses(
    latitude: float,
    longitude: float,
    distance_km: float,
    db: Session = Depends(get_db)
):
    addresses = get_all_addresses(db)
    result = []

    for addr in addresses:
        if is_within_distance(
            latitude,
            longitude,
            addr.latitude,
            addr.longitude,
            distance_km
        ):
            result.append(addr)

    return result
