from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()


class DimPlayer(Base):
    __tablename__ = "dim_player"

    player_id = Column(Integer, primary_key=True, index=True)
    player_name_std = Column(String, nullable=False)
    player_name_gps = Column(String, nullable=True)
    player_name_wyscout = Column(String, nullable=True)
    has_gps = Column(Boolean, nullable=False, default=False)
    has_wyscout = Column(Boolean, nullable=False, default=False)
    position = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=True, onupdate=datetime.utcnow)
    team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)

    team = relationship("DimTeam", backref="players", lazy="joined")
