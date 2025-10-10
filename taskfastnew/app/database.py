from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ----------------- إعداد الاتصال لـ SQLite -----------------
# SQLite لا تحتاج لـ .env أو User/Password، بل لملف فقط.
SQLALCHEMY_DATABASE_URL = "sqlite:///./lms.db"

# engine لـ SQLite (يسمح للـthreads بالعمل بشكل متوازٍ)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# تعريف الكائن الأساسي للـORM
Base = declarative_base()

# إعداد جلسة العمل
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ----------------- Dependency Injection -----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()