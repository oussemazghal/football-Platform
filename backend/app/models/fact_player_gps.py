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


class FactPlayerGPS(Base):
    __tablename__ = "fact_player_gps"

    gps_id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("dim_player.player_id"), nullable=False)
    team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)
    date_id = Column(Integer, ForeignKey("dim_date.date_id"), nullable=False)
    match_id = Column(Integer, ForeignKey("dim_match.match_id"), nullable=False)
    session_type = Column(String, nullable=False)
    gameweek = Column(Integer, nullable=True)
    opponent_team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=True)
    training_type = Column(String, nullable=True)
    j_day = Column(String, nullable=True)

    total_distance = Column(Float, nullable=True)
    total_duration = Column(Float, nullable=True)
    average_velocity = Column(Float, nullable=True)
    max_velocity = Column(Float, nullable=True)
    high_speed_distance = Column(Float, nullable=True)
    sprint_distance = Column(Float, nullable=True)
    player_load = Column(Float, nullable=True)
    player_load_per_minute = Column(Float, nullable=True)
    acceleration_efforts = Column(Integer, nullable=True)
    deceleration_efforts = Column(Integer, nullable=True)
    max_acceleration = Column(Float, nullable=True)
    max_deceleration = Column(Float, nullable=True)
    velocity_band_1_distance = Column(Float, nullable=True)
    velocity_band_2_distance = Column(Float, nullable=True)
    velocity_band_3_distance = Column(Float, nullable=True)
    velocity_band_4_distance = Column(Float, nullable=True)
    velocity_band_5_distance = Column(Float, nullable=True)
    velocity_band_6_distance = Column(Float, nullable=True)
    velocity_band_7_distance = Column(Float, nullable=True)
    velocity_band_8_distance = Column(Float, nullable=True)
    metabolic_power_high = Column(Float, nullable=True)
    equivalent_distance = Column(Float, nullable=True)
    avg_heart_rate = Column(Float, nullable=True)
    max_heart_rate = Column(Float, nullable=True)
    heart_rate_exertion = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    player = relationship("DimPlayer", lazy="joined")
    team = relationship("DimTeam", foreign_keys=[team_id], lazy="joined")
    date = relationship("DimDate", lazy="joined")
    match = relationship("DimMatch", lazy="joined")
    opponent_team = relationship("DimTeam", foreign_keys=[opponent_team_id], lazy="joined")
