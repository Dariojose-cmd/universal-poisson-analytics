import pandas as pd
import numpy as np
from datetime import datetime

class DataPipeline:
    """
    Handles data ingestion, cleaning, and time-decay calculations 
    for the universal Poisson engine.
    """
    def __init__(self, half_life_days: float = 45.0):
        self.half_life_days = half_life_days

    def calculate_temporal_weights(self, dates: pd.Series) -> np.ndarray:
        """
        Applies exponential time decay weights to match history.
        """
        current_date = datetime.now()
        delta_days = (current_date - pd.to_datetime(dates)).dt.days
        
        # Avoid division by zero and compute weights
        weights = np.exp(-np.log(2) * delta_days / self.half_life_days)
        return np.clip(weights, 0.001, 1.0)

    def prepare_dataset(self, filepath: str) -> pd.DataFrame:
        """
        Loads and prepares the core DataFrame for optimization.
        """
        df = pd.read_csv(filepath)
        required_cols = ['date', 'home_team', 'away_team', 'home_goals', 'away_goals']
        
        for col in required_cols:
            if col not in df.columns:
                raise ValueError(f"Missing required structural column: {col}")
                
        df['weight'] = self.calculate_temporal_weights(df['date'])
        return df 