from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    String,
    ForeignKey,
)
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()


class DimMatch(Base):
    __tablename__ = "dim_match"

    match_id = Column(Integer, primary_key=True, index=True)
    match_date = Column(DateTime(timezone=True), nullable=False)
    home_team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)
    away_team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)
    competition_id = Column(Integer, ForeignKey("dim_competition.competition_id"), nullable=False)
    home_score = Column(Integer, nullable=True)
    away_score = Column(Integer, nullable=True)
    match_description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    home_team = relationship("DimTeam", foreign_keys=[home_team_id], lazy="joined")
    away_team = relationship("DimTeam", foreign_keys=[away_team_id], lazy="joined")
    competition = relationship("DimCompetition", lazy="joined")
