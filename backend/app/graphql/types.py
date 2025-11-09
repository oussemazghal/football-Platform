import strawberry
from typing import List, Optional, Dict, Any
from datetime import datetime, date

from app.models.dim_player import DimPlayer
from app.models.dim_team import DimTeam
from app.models.dim_match import DimMatch
from app.models.dim_competition import DimCompetition
from app.models.fact_player_gps import FactPlayerGPS
from app.models.fact_player_wyscout import FactPlayerWyscout
from app.models.fact_wyscout_match import FactWyscoutMatch


@strawberry.type
class PlayerGPSStats:
    sessionType: str
    jDay: Optional[str]
    trainingType: Optional[str]
    totalDistance: Optional[float]
    totalDuration: Optional[float]
    averageVelocity: Optional[float]
    maxVelocity: Optional[float]
    highSpeedDistance: Optional[float]
    sprintDistance: Optional[float]
    playerLoad: Optional[float]
    playerLoadPerMinute: Optional[float]
    accelerationEfforts: Optional[int]
    decelerationEfforts: Optional[int]
    maxAcceleration: Optional[float]
    maxDeceleration: Optional[float]
    velocityBand1Distance: Optional[float]
    velocityBand2Distance: Optional[float]
    velocityBand3Distance: Optional[float]
    velocityBand4Distance: Optional[float]
    velocityBand5Distance: Optional[float]
    velocityBand6Distance: Optional[float]
    velocityBand7Distance: Optional[float]
    velocityBand8Distance: Optional[float]
    metabolicPowerHigh: Optional[float]
    equivalentDistance: Optional[float]
    avgHeartRate: Optional[float]
    maxHeartRate: Optional[float]
    heartRateExertion: Optional[float]

    @classmethod
    def from_model(cls, model: FactPlayerGPS) -> "PlayerGPSStats":
        try:
            return cls(
                sessionType=model.session_type,
                jDay=model.j_day,
                trainingType=model.training_type,
                totalDistance=model.total_distance,
                totalDuration=model.total_duration,
                averageVelocity=model.average_velocity,
                maxVelocity=model.max_velocity,
                highSpeedDistance=model.high_speed_distance,
                sprintDistance=model.sprint_distance,
                playerLoad=model.player_load,
                playerLoadPerMinute=model.player_load_per_minute,
                accelerationEfforts=model.acceleration_efforts,
                decelerationEfforts=model.deceleration_efforts,
                maxAcceleration=model.max_acceleration,
                maxDeceleration=model.max_deceleration,
                velocityBand1Distance=model.velocity_band_1_distance,
                velocityBand2Distance=model.velocity_band_2_distance,
                velocityBand3Distance=model.velocity_band_3_distance,
                velocityBand4Distance=model.velocity_band_4_distance,
                velocityBand5Distance=model.velocity_band_5_distance,
                velocityBand6Distance=model.velocity_band_6_distance,
                velocityBand7Distance=model.velocity_band_7_distance,
                velocityBand8Distance=model.velocity_band_8_distance,
                metabolicPowerHigh=model.metabolic_power_high,
                equivalentDistance=model.equivalent_distance,
                avgHeartRate=model.avg_heart_rate,
                maxHeartRate=model.max_heart_rate,
                heartRateExertion=model.heart_rate_exertion,
            )
        except AttributeError:
            return cls(
                sessionType="",
                jDay=None,
                trainingType=None,
                totalDistance=None,
                totalDuration=None,
                averageVelocity=None,
                maxVelocity=None,
                highSpeedDistance=None,
                sprintDistance=None,
                playerLoad=None,
                playerLoadPerMinute=None,
                accelerationEfforts=None,
                decelerationEfforts=None,
                maxAcceleration=None,
                maxDeceleration=None,
                velocityBand1Distance=None,
                velocityBand2Distance=None,
                velocityBand3Distance=None,
                velocityBand4Distance=None,
                velocityBand5Distance=None,
                velocityBand6Distance=None,
                velocityBand7Distance=None,
                velocityBand8Distance=None,
                metabolicPowerHigh=None,
                equivalentDistance=None,
                avgHeartRate=None,
                maxHeartRate=None,
                heartRateExertion=None,
            )


@strawberry.type
class PlayerWyscoutStats:
    wyscoutPlayerId: int
    periode: Optional[str]
    segment: Optional[str]
    minutesPlayed: Optional[int]
    position: Optional[str]

    # Attack metrics
    attackButs: Optional[int]
    attackXg: Optional[float]
    attackTirsTotal: Optional[int]
    attackTirsCadres: Optional[int]
    attackPassesDecisives: Optional[int]
    attackDribblesTotal: Optional[int]
    attackDribblesReussis: Optional[int]
    attackDuelsOffensifsTotal: Optional[int]
    attackDuelsOffensifsGagnes: Optional[int]
    attackTouchesSurfaceReparation: Optional[int]
    attackHorsJeu: Optional[int]
    attackCoursesProgressives: Optional[int]
    attackFautesSubies: Optional[int]
    attackCentresTotal: Optional[int]
    attackCentresPrecis: Optional[int]

    # Defense metrics
    defenseDuelsDefensifsTotal: Optional[int]
    defenseDuelsDefensifsGagnes: Optional[int]
    defenseDuelsAeriensTotal: Optional[int]
    defenseDuelsAeriensGagnes: Optional[int]
    defenseTaclesGlissesTotal: Optional[int]
    defenseTaclesGlissesReussis: Optional[int]
    defenseInterceptionsTotal: Optional[int]
    defenseDegagementsTotal: Optional[int]
    defenseFautesTotal: Optional[int]
    defenseCartonsJaunes: Optional[int]
    defenseCartonsRouges: Optional[int]
    defenseDuelsPerdusTotal: Optional[int]
    defenseDuelsPerdusGagnes: Optional[int]

    # Pass metrics
    passPassesTotal: Optional[int]
    passPassesPrecises: Optional[int]
    passPassesLonguesTotal: Optional[int]
    passPassesLonguesPrecises: Optional[int]
    passCentresTotal: Optional[int]
    passCentresPrecis: Optional[int]
    passXa: Optional[float]
    passPassesTiers3Total: Optional[int]
    passPassesTiers3Precises: Optional[int]
    passPassesAvantTotal: Optional[int]
    passPassesAvantPrecises: Optional[int]
    passPassesArriereTotal: Optional[int]
    passPassesArrierePrecises: Optional[int]
    passPassesProfondeurTotal: Optional[int]
    passPassesProfondeurPrecises: Optional[int]
    passPassesReceptionnees: Optional[int]
    passSecondesPassesDecisives: Optional[int]
    passPassesSurfaceTotal: Optional[int]
    passPassesSurfacePrecises: Optional[int]

    # General metrics
    generalActionsTotal: Optional[int]
    generalActionsReussies: Optional[int]
    generalDuelsTotal: Optional[int]
    generalDuelsGagnes: Optional[int]
    generalPertesPropreTerrain: Optional[int]
    generalRecuperationsTerrainAdverse: Optional[int]

    # Goalkeeper metrics
    goalkeeperButsConcedes: Optional[int]
    goalkeeperXcg: Optional[float]
    goalkeeperTirsContreTotal: Optional[int]
    goalkeeperTirsContreCadres: Optional[int]
    goalkeeperArretsTotal: Optional[int]
    goalkeeperArretsReflexes: Optional[int]
    goalkeeperSortiesTotal: Optional[int]
    goalkeeperPassesLonguesTotal: Optional[int]
    goalkeeperPassesLonguesPrecises: Optional[int]
    goalkeeperPassesCourtesTotal: Optional[int]
    goalkeeperPassesCourtesPrecises: Optional[int]
    goalkeeperButCoupFranc: Optional[int]
    goalkeeperButCoupFrancCourtes: Optional[int]
    goalkeeperButCoupFrancLongues: Optional[int]
    goalkeeperPlace: Optional[int]
    createdAt: Optional[datetime]

    @classmethod
    def from_model(cls, model: FactPlayerWyscout) -> "PlayerWyscoutStats":
        try:
            return cls(
                wyscoutPlayerId=model.wyscout_player_id,
                periode=model.periode,
                segment=model.segment,
                minutesPlayed=model.minutes_played,
                position=model.position,
                attackButs=model.attack_buts,
                attackXg=model.attack_xg,
                attackTirsTotal=model.attack_tirs_total,
                attackTirsCadres=model.attack_tirs_cadres,
                attackPassesDecisives=model.attack_passes_decisives,
                attackDribblesTotal=model.attack_dribbles_total,
                attackDribblesReussis=model.attack_dribbles_reussis,
                attackDuelsOffensifsTotal=model.attack_duels_offensifs_total,
                attackDuelsOffensifsGagnes=model.attack_duels_offensifs_gagnes,
                attackTouchesSurfaceReparation=model.attack_touches_surface_reparation,
                attackHorsJeu=model.attack_hors_jeu,
                attackCoursesProgressives=model.attack_courses_progressives,
                attackFautesSubies=model.attack_fautes_subies,
                attackCentresTotal=model.attack_centres_total,
                attackCentresPrecis=model.attack_centres_precis,
                defenseDuelsDefensifsTotal=model.defense_duels_defensifs_total,
                defenseDuelsDefensifsGagnes=model.defense_duels_defensifs_gagnes,
                defenseDuelsAeriensTotal=model.defense_duels_aeriens_total,
                defenseDuelsAeriensGagnes=model.defense_duels_aeriens_gagnes,
                defenseTaclesGlissesTotal=model.defense_tacles_glisses_total,
                defenseTaclesGlissesReussis=model.defense_tacles_glisses_reussis,
                defenseInterceptionsTotal=model.defense_interceptions_total,
                defenseDegagementsTotal=model.defense_degagements_total,
                defenseFautesTotal=model.defense_fautes_total,
                defenseCartonsJaunes=model.defense_cartons_jaunes,
                defenseCartonsRouges=model.defense_cartons_rouges,
                defenseDuelsPerdusTotal=model.defense_duels_perdus_total,
                defenseDuelsPerdusGagnes=model.defense_duels_perdus_gagnes,
                passPassesTotal=model.pass_passes_total,
                passPassesPrecises=model.pass_passes_precises,
                passPassesLonguesTotal=model.pass_passes_longues_total,
                passPassesLonguesPrecises=model.pass_passes_longues_precises,
                passCentresTotal=model.pass_centres_total,
                passCentresPrecis=model.pass_centres_precis,
                passXa=model.pass_xa,
                passPassesTiers3Total=model.pass_passes_tiers3_total,
                passPassesTiers3Precises=model.pass_passes_tiers3_precises,
                passPassesAvantTotal=model.pass_passes_avant_total,
                passPassesAvantPrecises=model.pass_passes_avant_precises,
                passPassesArriereTotal=model.pass_passes_arriere_total,
                passPassesArrierePrecises=model.pass_passes_arriere_precises,
                passPassesProfondeurTotal=model.pass_passes_profondeur_total,
                passPassesProfondeurPrecises=model.pass_passes_profondeur_precises,
                passPassesReceptionnees=model.pass_passes_receptionnees,
                passSecondesPassesDecisives=model.pass_secondes_passes_decisives,
                passPassesSurfaceTotal=model.pass_passes_surface_total,
                passPassesSurfacePrecises=model.pass_passes_surface_precises,
                generalActionsTotal=model.general_actions_total,
                generalActionsReussies=model.general_actions_reussies,
                generalDuelsTotal=model.general_duels_total,
                generalDuelsGagnes=model.general_duels_gagnes,
                generalPertesPropreTerrain=model.general_pertes_propre_terrain,
                generalRecuperationsTerrainAdverse=model.general_recuperations_terrain_adverse,
                goalkeeperButsConcedes=model.goalkeeper_buts_concedes,
                goalkeeperXcg=model.goalkeeper_xcg,
                goalkeeperTirsContreTotal=model.goalkeeper_tirs_contre_total,
                goalkeeperTirsContreCadres=model.goalkeeper_tirs_contre_cadres,
                goalkeeperArretsTotal=model.goalkeeper_arrets_total,
                goalkeeperArretsReflexes=model.goalkeeper_arrets_reflexes,
                goalkeeperSortiesTotal=model.goalkeeper_sorties_total,
                goalkeeperPassesLonguesTotal=model.goalkeeper_passes_longues_total,
                goalkeeperPassesLonguesPrecises=model.goalkeeper_passes_longues_precises,
                goalkeeperPassesCourtesTotal=model.goalkeeper_passes_courtes_total,
                goalkeeperPassesCourtesPrecises=model.goalkeeper_passes_courtes_precises,
                goalkeeperButCoupFranc=model.goalkeeper_but_coup_franc,
                goalkeeperButCoupFrancCourtes=model.goalkeeper_but_coup_franc_courtes,
                goalkeeperButCoupFrancLongues=model.goalkeeper_but_coup_franc_longues,
                goalkeeperPlace=model.goalkeeper_place,
                createdAt=model.created_at,
            )
        except AttributeError:
            return cls(
                wyscoutPlayerId=0,
                periode=None,
                segment=None,
                minutesPlayed=None,
                position=None,
                attackButs=None,
                attackXg=None,
                attackTirsTotal=None,
                attackTirsCadres=None,
                attackPassesDecisives=None,
                attackDribblesTotal=None,
                attackDribblesReussis=None,
                attackDuelsOffensifsTotal=None,
                attackDuelsOffensifsGagnes=None,
                attackTouchesSurfaceReparation=None,
                attackHorsJeu=None,
                attackCoursesProgressives=None,
                attackFautesSubies=None,
                attackCentresTotal=None,
                attackCentresPrecis=None,
                defenseDuelsDefensifsTotal=None,
                defenseDuelsDefensifsGagnes=None,
                defenseDuelsAeriensTotal=None,
                defenseDuelsAeriensGagnes=None,
                defenseTaclesGlissesTotal=None,
                defenseTaclesGlissesReussis=None,
                defenseInterceptionsTotal=None,
                defenseDegagementsTotal=None,
                defenseFautesTotal=None,
                defenseCartonsJaunes=None,
                defenseCartonsRouges=None,
                defenseDuelsPerdusTotal=None,
                defenseDuelsPerdusGagnes=None,
                passPassesTotal=None,
                passPassesPrecises=None,
                passPassesLonguesTotal=None,
                passPassesLonguesPrecises=None,
                passCentresTotal=None,
                passCentresPrecis=None,
                passXa=None,
                passPassesTiers3Total=None,
                passPassesTiers3Precises=None,
                passPassesAvantTotal=None,
                passPassesAvantPrecises=None,
                passPassesArriereTotal=None,
                passPassesArrierePrecises=None,
                passPassesProfondeurTotal=None,
                passPassesProfondeurPrecises=None,
                passPassesReceptionnees=None,
                passSecondesPassesDecisives=None,
                passPassesSurfaceTotal=None,
                passPassesSurfacePrecises=None,
                generalActionsTotal=None,
                generalActionsReussies=None,
                generalDuelsTotal=None,
                generalDuelsGagnes=None,
                generalPertesPropreTerrain=None,
                generalRecuperationsTerrainAdverse=None,
                goalkeeperButsConcedes=None,
                goalkeeperXcg=None,
                goalkeeperTirsContreTotal=None,
                goalkeeperTirsContreCadres=None,
                goalkeeperArretsTotal=None,
                goalkeeperArretsReflexes=None,
                goalkeeperSortiesTotal=None,
                goalkeeperPassesLonguesTotal=None,
                goalkeeperPassesLonguesPrecises=None,
                goalkeeperPassesCourtesTotal=None,
                goalkeeperPassesCourtesPrecises=None,
                goalkeeperButCoupFranc=None,
                goalkeeperButCoupFrancCourtes=None,
                goalkeeperButCoupFrancLongues=None,
                goalkeeperPlace=None,
                createdAt=None,
            )


@strawberry.type
class TrainingCycle:
    date: str
    sessionType: str
    jDay: str
    trainingType: Optional[str]
    totalDistance: Optional[float]
    playerLoad: Optional[float]

    @classmethod
    def from_model(cls, model: FactPlayerGPS) -> "TrainingCycle":
        return cls(
            date=str(model.created_at.date()) if model.created_at else "",
            sessionType=model.session_type,
            jDay=model.j_day or "",
            trainingType=model.training_type,
            totalDistance=model.total_distance,
            playerLoad=model.player_load,
        )


@strawberry.type
class Team:
    teamId: int
    teamNameStd: str
    teamNameGps: Optional[str]
    teamNameWyscout: Optional[str]
    hasGps: bool
    hasWyscout: bool
    createdAt: Optional[datetime]
    updatedAt: Optional[datetime]

    @classmethod
    def from_model(cls, model: DimTeam) -> "Team":
        return cls(
            teamId=model.team_id,
            teamNameStd=model.team_name_std,
            teamNameGps=model.team_name_gps,
            teamNameWyscout=model.team_name_wyscout,
            hasGps=model.has_gps,
            hasWyscout=model.has_wyscout,
            createdAt=model.created_at,
            updatedAt=model.updated_at,
        )


@strawberry.type
class Player:
    playerId: int
    nameStd: str
    nameGPS: Optional[str]
    nameWyscout: Optional[str]
    position: Optional[str]
    hasGPS: bool
    hasWyscout: bool
    team: Team
    gpsStats: List[PlayerGPSStats]
    wyscoutStats: List[PlayerWyscoutStats]

    @classmethod
    def from_model(cls, model: DimPlayer) -> "Player":
        team = Team.from_model(model.team) if model.team else None
        return cls(
            playerId=model.player_id,
            nameStd=model.player_name_std,
            nameGPS=model.player_name_gps,
            nameWyscout=model.player_name_wyscout,
            position=model.position,
            hasGPS=model.has_gps,
            hasWyscout=model.has_wyscout,
            team=team,
            gpsStats=[],
            wyscoutStats=[],
        )


@strawberry.type
class TeamRoster:
    teamId: int
    players: List[Player]


@strawberry.type
class TeamPerformance:
    # Extend with detailed performance metrics...
    # For now, a placeholder with list of Wyscout matches stats
    matchesStats: List[Any]

    @classmethod
    def from_wyscout_list(cls, wyscout_matches: List[FactWyscoutMatch]) -> "TeamPerformance":
        return cls(matchesStats=wyscout_matches)


@strawberry.type
class Match:
    matchId: int
    matchDate: datetime
    homeTeamId: int
    awayTeamId: int
    competitionId: int
    homeScore: Optional[int]
    awayScore: Optional[int]
    matchDescription: Optional[str]
    createdAt: Optional[datetime]

    @classmethod
    def from_model(cls, model: DimMatch) -> "Match":
        return cls(
            matchId=model.match_id,
            matchDate=model.match_date,
            homeTeamId=model.home_team_id,
            awayTeamId=model.away_team_id,
            competitionId=model.competition_id,
            homeScore=model.home_score,
            awayScore=model.away_score,
            matchDescription=model.match_description,
            createdAt=model.created_at,
        )


@strawberry.type
class MatchCompleteStats:
    match: Match
    gpsStats: List[PlayerGPSStats]
    wyscoutPlayerStats: List[PlayerWyscoutStats]
    wyscoutMatchStats: List[FactWyscoutMatch]


@strawberry.type
class Competition:
    competitionId: int
    competitionName: str
    competitionType: str
    country: str
    createdAt: Optional[datetime]

    @classmethod
    def from_model(cls, model: DimCompetition) -> "Competition":
        return cls(
            competitionId=model.competition_id,
            competitionName=model.competition_name,
            competitionType=model.competition_type,
            country=model.country,
            createdAt=model.created_at,
        )


@strawberry.type
class PlayerPerformance:
    gps_stats: List[PlayerGPSStats]
    wyscout_stats: List[PlayerWyscoutStats]


@strawberry.type
class PlayerComparison:
    players: List[Player]
# Ajouter à la fin du fichier app/graphql/types.py

@strawberry.type
class KPIStats:
    winRate: float
    avgGoals: float
    squadSize: int
    performanceTrend: float

@strawberry.type
class MatchData:
    id: int
    homeTeam: str
    awayTeam: str
    score: str
    date: str
    possession: float
    shots: int

@strawberry.type
class ActivityItem:
    id: int
    player: str
    action: str
    time: str
    match: str

@strawberry.type
class AlertItem:
    id: int
    type: str
    message: str
    severity: str
    timestamp: str

@strawberry.type
class DashboardData:
    kpis: KPIStats
    matches: List[MatchData]
    activities: List[ActivityItem]
    alerts: List[AlertItem]
