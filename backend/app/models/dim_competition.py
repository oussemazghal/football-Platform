from sqlalchemy import Column, Integer, String, DateTime, Index
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()


class DimCompetition(Base):
    __tablename__ = "dim_competition"

    competition_id = Column(Integer, primary_key=True, index=True)
    competition_name = Column(String, nullable=False, unique=True)
    competition_type = Column(String, nullable=False)
    country = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    __table_args__ = (Index("ix_competition_name", "competition_name"),)
