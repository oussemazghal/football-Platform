from sqlalchemy import Column, Integer, Date, String, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class DimDate(Base):
    __tablename__ = "dim_date"

    date_id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False, unique=True)
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    day = Column(Integer, nullable=False)
    quarter = Column(Integer, nullable=False)
    week_of_year = Column(Integer, nullable=False)
    day_of_week = Column(Integer, nullable=False)
    day_name = Column(String, nullable=False)
    month_name = Column(String, nullable=False)
    is_weekend = Column(Boolean, nullable=False)
    season = Column(String, nullable=False)
