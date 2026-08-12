"""مخططات Pydantic لطلبات واستجابات واجهة الأجهزة."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class DeviceCreate(BaseModel):
    """البيانات اللازمة لإضافة جهاز طبي جديد."""

    name: str = Field(min_length=1, max_length=150)
    model: str = Field(min_length=1, max_length=150)
    serial_number: str = Field(min_length=1, max_length=150)
    manufacturer: str = Field(min_length=1, max_length=150)
    supplier: str = Field(min_length=1, max_length=150)
    location: str = Field(min_length=1, max_length=255)
    purchase_date: date
    warranty_end: date


class DeviceRead(DeviceCreate):
    """تمثيل جهاز طبي في استجابة API."""

    id: int

    model_config = ConfigDict(from_attributes=True)
