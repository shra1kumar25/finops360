
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from app.database import Base


class CloudAccount(Base):
    __tablename__ = "cloud_accounts"

    id = Column(Integer, primary_key=True, index=True)

    account_name = Column(String(100), nullable=False)

    provider = Column(String(50), nullable=False)

    account_identifier = Column(String(100), unique=True, nullable=False)

    region = Column(String(100), nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

