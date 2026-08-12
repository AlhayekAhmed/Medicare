"""نماذج قاعدة البيانات الخاصة بأصول Medi-CARE."""

from datetime import date

from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Device(Base):
    """يمثل جهازاً طبياً مسجلاً في سجل الأصول."""

    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    model: Mapped[str] = mapped_column(String(150), nullable=False)
    serial_number: Mapped[str] = mapped_column(String(150), unique=True, nullable=False, index=True)
    manufacturer: Mapped[str] = mapped_column(String(150), nullable=False)
    supplier: Mapped[str] = mapped_column(String(150), nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
    purchase_date: Mapped[date] = mapped_column(Date, nullable=False)
    warranty_end: Mapped[date] = mapped_column(Date, nullable=False)
