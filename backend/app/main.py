"""واجهة REST API للمرحلة الأولى من Medi-CARE."""

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Medi-CARE API",
    version="0.1.0",
    description="واجهة إدارة الأجهزة الطبية للمرحلة الأولى من Medi-CARE.",
)


@app.post(
    "/devices/",
    response_model=schemas.DeviceRead,
    status_code=status.HTTP_201_CREATED,
    tags=["Devices"],
)
def create_device(device: schemas.DeviceCreate, db: Session = Depends(get_db)):
    """إضافة جهاز طبي إلى سجل الأصول."""
    try:
        return crud.create_device(db, device)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="الرقم التسلسلي مسجل مسبقاً.",
        ) from exc


@app.get("/devices/", response_model=list[schemas.DeviceRead], tags=["Devices"])
def read_devices(db: Session = Depends(get_db)):
    """استرجاع جميع الأجهزة الطبية المسجلة."""
    return crud.get_devices(db)


@app.get("/devices/{device_id}", response_model=schemas.DeviceRead, tags=["Devices"])
def read_device(device_id: int, db: Session = Depends(get_db)):
    """استرجاع جهاز طبي واحد بالمعرف."""
    device = crud.get_device(db, device_id)
    if device is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="الجهاز غير موجود.",
        )
    return device
