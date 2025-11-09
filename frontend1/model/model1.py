import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
import sqlalchemy

class PerformancePredictor:
    def __init__(self, db_url):
        self.db_url = db_url
        self.model = None
        self.scaler = StandardScaler()
        
    def load_data(self):
        """Charge les données depuis le data warehouse"""
        engine = sqlalchemy.create_engine(self.db_url)
        
        # Chargement des données
        query = """
        SELECT 
            p.player_id, p.position,
            g.date_id, g.session_type, g.j_day,
            g.total_distance, g.high_speed_distance, g.sprint_distance,
            g.player_load, g.acceleration_efforts, g.max_velocity,
            w.attack_buts, w.attack_xg, w.attack_tirs_total,
            w.pass_passes_precises, w.defense_interceptions_total,
            w.general_duels_gagnes, w.minutes_played,
            d.date, m.home_team_id, m.away_team_id
        FROM fact_player_gps g
        JOIN fact_player_wyscout w ON g.player_id = w.player_id AND g.date_id = w.date_id
        JOIN dim_player p ON g.player_id = p.player_id
        JOIN dim_date d ON g.date_id = d.date_id
        LEFT JOIN dim_match m ON g.match_id = m.match_id
        WHERE g.session_type IN ('match', 'training')
        ORDER BY p.player_id, d.date
        """
        
        return pd.read_sql(query, engine)
    
    def calculate_training_cycle(self, df):
        """Calcule les cycles J-5 à J-1"""
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values(['player_id', 'date'])
        
        # Identifier les jours de match
        match_days = df[df['session_type'] == 'match'].copy()
        match_days['next_match_date'] = match_days.groupby('player_id')['date'].shift(-1)
        
        # Fusionner et calculer J-jours
        df = df.merge(match_days[['player_id', 'date', 'next_match_date']], 
                     on=['player_id', 'date'], how='left')
        df['next_match_date'] = df.groupby('player_id')['next_match_date'].ffill()
        df['days_to_match'] = (df['next_match_date'] - df['date']).dt.days
        df['j_day'] = df['days_to_match'].apply(lambda x: f'J-{x}' if pd.notnull(x) and x <= 5 else 'Other')
        
        return df
    
    def create_performance_score(self, df):
        """Crée un score de performance historique (1-10)"""
        # Métriques clés par position
        position_metrics = {
            'Goalkeeper': ['goalkeeper_arrets_total', 'goalkeeper_buts_concedes', 'goalkeeper_xcg'],
            'Defender': ['defense_interceptions_total', 'defense_duels_defensifs_gagnes', 'defense_tacles_glisses_reussis'],
            'Midfielder': ['pass_passes_precises', 'general_duels_gagnes', 'attack_passes_decisives'],
            'Forward': ['attack_buts', 'attack_xg', 'attack_tirs_cadres']
        }
        
        df['performance_score'] = 5.0  # Score par défaut
        
        for position, metrics in position_metrics.items():
            position_mask = df['position'] == position
            for metric in metrics:
                if metric in df.columns:
                    # Normalisation et pondération
                    normalized = (df[metric] - df[metric].mean()) / df[metric].std()
                    df.loc[position_mask, 'performance_score'] += normalized.fillna(0) * 0.5
        
        # Limiter entre 1 et 10
        df['performance_score'] = df['performance_score'].clip(1, 10)
        return df
    
    def prepare_sequences(self, df, sequence_length=15):
        """Prépare les séquences pour le LSTM"""
        features = [
            'total_distance', 'high_speed_distance', 'sprint_distance', 
            'player_load', 'acceleration_efforts', 'max_velocity',
            'performance_score', 'days_to_match'
        ]
        
        sequences = []
        targets = []
        
        for player_id in df['player_id'].unique():
            player_data = df[df['player_id'] == player_id].sort_values('date')
            player_data = player_data[features].fillna(0)
            
            # Normalisation
            player_data_scaled = self.scaler.fit_transform(player_data)
            
            # Création des séquences
            for i in range(len(player_data_scaled) - sequence_length):
                seq = player_data_scaled[i:i + sequence_length]
                target = player_data_scaled[i + sequence_length][6]  # performance_score
                
                sequences.append(seq)
                targets.append(target)
        
        return np.array(sequences), np.array(targets)
    
    def build_model(self, input_shape):
        """Construit le modèle LSTM"""
        model = Sequential([
            LSTM(64, return_sequences=True, input_shape=input_shape),
            Dropout(0.2),
            LSTM(32, return_sequences=False),
            Dropout(0.2),
            Dense(16, activation='relu'),
            Dense(1, activation='sigmoid')  # Sortie entre 0 et 1
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        return model
    
    def train(self):
        """Entraîne le modèle complet"""
        print("📊 Chargement des données...")
        df = self.load_data()
        
        print("🔄 Calcul des cycles d'entraînement...")
        df = self.calculate_training_cycle(df)
        
        print("🎯 Calcul des scores de performance...")
        df = self.create_performance_score(df)
        
        print("🧠 Préparation des séquences LSTM...")
        X, y = self.prepare_sequences(df)
        
        print(f"📈 Données d'entraînement: {X.shape} séquences")
        
        # Split train/test
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Construction et entraînement du modèle
        self.model = self.build_model((X_train.shape[1], X_train.shape[2]))
        
        print("🚀 Entraînement du modèle LSTM...")
        history = self.model.fit(
            X_train, y_train,
            validation_data=(X_test, y_test),
            epochs=50,
            batch_size=32,
            verbose=1
        )
        
        # Évaluation
        loss, mae = self.model.evaluate(X_test, y_test)
        print(f"✅ Modèle entraîné - MAE: {mae:.3f}")
        
        return history

# Utilisation
if __name__ == "__main__":
    predictor = PerformancePredictor("postgresql://user:pass@host:port/dbname")
    history = predictor.train()
    predictor.model.save("ai-model/model/lstm_model.h5")