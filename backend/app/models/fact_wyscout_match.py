from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()


class FactWyscoutMatch(Base):
    __tablename__ = "fact_wyscout_match"

    wyscout_match_id = Column(Integer, primary_key=True, index=True)
    match_id = Column(Integer, ForeignKey("dim_match.match_id"), nullable=False)
    team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)
    opponent_team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)
    date_id = Column(Integer, ForeignKey("dim_date.date_id"), nullable=False)
    competition_id = Column(Integer, ForeignKey("dim_competition.competition_id"), nullable=False)

    periode = Column(String, nullable=True)
    segment = Column(String, nullable=True)
    formation = Column(String, nullable=True)
    formation_pct = Column(Float, nullable=True)

    # TODO: Include ALL attack, defense, pass, general, indice metrics from the complete schema
    # For demonstration, a few sample fields below (extend as needed)
    attack_index = Column(Float, nullable=True)
    defense_index = Column(Float, nullable=True)
    pass_index = Column(Float, nullable=True)
    general_index = Column(Float, nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    match = relationship("DimMatch", lazy="joined")
    team = relationship("DimTeam", foreign_keys=[team_id], lazy="joined")
    opponent_team = relationship("DimTeam", foreign_keys=[opponent_team_id], lazy="joined")
    date = relationship("DimDate", lazy="joined")
    competition = relationship("DimCompetition", lazy="joined")
