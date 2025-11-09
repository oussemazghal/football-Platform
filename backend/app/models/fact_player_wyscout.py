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


class FactPlayerWyscout(Base):
    __tablename__ = "fact_player_wyscout"

    wyscout_player_id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("dim_player.player_id"), nullable=False)
    team_id = Column(Integer, ForeignKey("dim_team.team_id"), nullable=False)
    match_id = Column(Integer, ForeignKey("dim_match.match_id"), nullable=False)
    date_id = Column(Integer, ForeignKey("dim_date.date_id"), nullable=False)
    competition_id = Column(Integer, ForeignKey("dim_competition.competition_id"), nullable=False)

    periode = Column(String, nullable=True)
    segment = Column(String, nullable=True)
    minutes_played = Column(Integer, nullable=True)
    position = Column(String, nullable=True)

    # ATTACK
    attack_buts = Column(Integer, nullable=True)
    attack_xg = Column(Float, nullable=True)
    attack_tirs_total = Column(Integer, nullable=True)
    attack_tirs_cadres = Column(Integer, nullable=True)
    attack_passes_decisives = Column(Integer, nullable=True)
    attack_dribbles_total = Column(Integer, nullable=True)
    attack_dribbles_reussis = Column(Integer, nullable=True)
    attack_duels_offensifs_total = Column(Integer, nullable=True)
    attack_duels_offensifs_gagnes = Column(Integer, nullable=True)
    attack_touches_surface_reparation = Column(Integer, nullable=True)
    attack_hors_jeu = Column(Integer, nullable=True)
    attack_courses_progressives = Column(Integer, nullable=True)
    attack_fautes_subies = Column(Integer, nullable=True)
    attack_centres_total = Column(Integer, nullable=True)
    attack_centres_precis = Column(Integer, nullable=True)

    # DEFENSE
    defense_duels_defensifs_total = Column(Integer, nullable=True)
    defense_duels_defensifs_gagnes = Column(Integer, nullable=True)
    defense_duels_aeriens_total = Column(Integer, nullable=True)
    defense_duels_aeriens_gagnes = Column(Integer, nullable=True)
    defense_tacles_glisses_total = Column(Integer, nullable=True)
    defense_tacles_glisses_reussis = Column(Integer, nullable=True)
    defense_interceptions_total = Column(Integer, nullable=True)
    defense_degagements_total = Column(Integer, nullable=True)
    defense_fautes_total = Column(Integer, nullable=True)
    defense_cartons_jaunes = Column(Integer, nullable=True)
    defense_cartons_rouges = Column(Integer, nullable=True)
    defense_duels_perdus_total = Column(Integer, nullable=True)
    defense_duels_perdus_gagnes = Column(Integer, nullable=True)

    # PASS
    pass_passes_total = Column(Integer, nullable=True)
    pass_passes_precises = Column(Integer, nullable=True)
    pass_passes_longues_total = Column(Integer, nullable=True)
    pass_passes_longues_precises = Column(Integer, nullable=True)
    pass_centres_total = Column(Integer, nullable=True)
    pass_centres_precis = Column(Integer, nullable=True)
    pass_xa = Column(Float, nullable=True)
    pass_passes_tiers3_total = Column(Integer, nullable=True)
    pass_passes_tiers3_precises = Column(Integer, nullable=True)
    pass_passes_avant_total = Column(Integer, nullable=True)
    pass_passes_avant_precises = Column(Integer, nullable=True)
    pass_passes_arriere_total = Column(Integer, nullable=True)
    pass_passes_arriere_precises = Column(Integer, nullable=True)
    pass_passes_profondeur_total = Column(Integer, nullable=True)
    pass_passes_profondeur_precises = Column(Integer, nullable=True)
    pass_passes_receptionnees = Column(Integer, nullable=True)
    pass_secondes_passes_decisives = Column(Integer, nullable=True)
    pass_passes_surface_total = Column(Integer, nullable=True)
    pass_passes_surface_precises = Column(Integer, nullable=True)

    # GENERAL
    general_actions_total = Column(Integer, nullable=True)
    general_actions_reussies = Column(Integer, nullable=True)
    general_duels_total = Column(Integer, nullable=True)
    general_duels_gagnes = Column(Integer, nullable=True)
    general_pertes_propre_terrain = Column(Integer, nullable=True)
    general_recuperations_terrain_adverse = Column(Integer, nullable=True)

    # GOALKEEPER
    goalkeeper_buts_concedes = Column(Integer, nullable=True)
    goalkeeper_xcg = Column(Float, nullable=True)
    goalkeeper_tirs_contre_total = Column(Integer, nullable=True)
    goalkeeper_tirs_contre_cadres = Column(Integer, nullable=True)
    goalkeeper_arrets_total = Column(Integer, nullable=True)
    goalkeeper_arrets_reflexes = Column(Integer, nullable=True)
    goalkeeper_sorties_total = Column(Integer, nullable=True)
    goalkeeper_passes_longues_total = Column(Integer, nullable=True)
    goalkeeper_passes_longues_precises = Column(Integer, nullable=True)
    goalkeeper_passes_courtes_total = Column(Integer, nullable=True)
    goalkeeper_passes_courtes_precises = Column(Integer, nullable=True)
    goalkeeper_but_coup_franc = Column(Integer, nullable=True)
    goalkeeper_but_coup_franc_courtes = Column(Integer, nullable=True)
    goalkeeper_but_coup_franc_longues = Column(Integer, nullable=True)
    goalkeeper_place = Column(Integer, nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    player = relationship("DimPlayer", lazy="joined")
    team = relationship("DimTeam", lazy="joined")
    match = relationship("DimMatch", lazy="joined")
    date = relationship("DimDate", lazy="joined")
    competition = relationship("DimCompetition", lazy="joined")
