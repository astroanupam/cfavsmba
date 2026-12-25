import os
from pathlib import Path
from sqlalchemy import create_engine, String, Text, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

if os.getenv("ASTROSENSE_DATA_DIR") and not os.getenv("DATABASE_URL"):
    _data_dir = Path(os.environ["ASTROSENSE_DATA_DIR"])
    _data_dir.mkdir(parents=True, exist_ok=True)
    DATABASE_URL = f"sqlite:///{(_data_dir / 'astrosense.db').as_posix()}"
else:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./astrosense.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
class Base(DeclarativeBase): pass
class CaseRecord(Base):
    __tablename__ = "career_cases"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    case_name: Mapped[str] = mapped_column(String(200), nullable=False)
    payload_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
