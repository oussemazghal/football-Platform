from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()


class DimTeam(Base):
    __tablename__ = "dim_team"

    team_id = Column(Integer, primary_key=True, index=True)
    team_name_std = Column(String, nullable=False, unique=True)
    team_name_gps = Column(String, nullable=True)
    team_name_wyscout = Column(String, nullable=True)
    has_gps = Column(Boolean, nullable=False, default=False)
    has_wyscout = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=True, onupdate=datetime.utcnow)
