"""عمليات الوصول إلى بيانات الأجهزة في Medi-CARE."""

from sqlalchemy.orm import Session

from . import models, schemas


def create_device(db: Session, device: schemas.DeviceCreate) -> models.Device:
    """ينشئ جهازاً جديداً ويحفظه في قاعدة البيانات."""
    db_device = models.Device(**device.model_dump())
    db.add(db_device)
    db.commit()
    db.refresh(db_device)
    return db_device


def get_devices(db: Session) -> list[models.Device]:
    """يعيد جميع الأجهزة مرتبة من الأحدث إلى الأقدم حسب المعرف."""
    return db.query(models.Device).order_by(models.Device.id.desc()).all()


def get_device(db: Session, device_id: int) -> models.Device | None:
    """يعيد جهازاً واحداً بالمعرف أو None إذا لم يوجد."""
    return db.query(models.Device).filter(models.Device.id == device_id).first()
