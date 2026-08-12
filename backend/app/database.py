"""إعداد اتصال قاعدة البيانات لتطبيق Medi-CARE.

غيّر قيمة DATABASE_URL فقط عند الانتقال من SQLite إلى PostgreSQL.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Development default. Example PostgreSQL URL:
# postgresql+psycopg://username:password@localhost:5432/medicare
DATABASE_URL = "sqlite:///./medicare.db"

engine_options: dict[str, object] = {}
if DATABASE_URL.startswith("sqlite"):
    engine_options["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, **engine_options)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """الفئة الأساسية لجميع نماذج SQLAlchemy."""


def get_db():
    """يوفر جلسة قاعدة بيانات لكل طلب HTTP ثم يغلقها بأمان."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
