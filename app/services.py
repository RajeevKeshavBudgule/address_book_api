from sqlalchemy.orm import Session
from .models import Address

def create_address(db: Session, data):
    address = Address(
        name=data.name,
        street=data.street,
        city=data.city,
        latitude=data.latitude,
        longitude=data.longitude
    )
    db.add(address)
    db.commit()
    db.refresh(address)
    return address

def get_all_addresses(db: Session):
    return db.query(Address).all()

def delete_address(db: Session, address_id: int):
    address = db.query(Address).filter(Address.id == address_id).first()
    if address:
        db.delete(address)
        db.commit()
    return address
