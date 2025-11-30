import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib
import os

MODEL_PATH = "emission_model.pkl"

def generate_synthetic_data(n_samples=1000):
    """Generates synthetic logistics data for training."""
    np.random.seed(42)
    data = {
        'distance_km': np.random.uniform(10, 500, n_samples),
        'load_weight_kg': np.random.uniform(5, 1000, n_samples),
        'traffic_factor': np.random.uniform(1.0, 3.0, n_samples), # 1.0 free flow, 3.0 heavy jam
        'vehicle_efficiency_index': np.random.choice([0.8, 1.0, 1.5], n_samples), # EV, Van, Truck
    }
    df = pd.DataFrame(data)
    
    # Physics approximation for target: CO2
    # Base emission * distance * load_factor * traffic * vehicle_type
    df['co2_kg'] = (
        (df['distance_km'] * 0.15) * (1 + df['load_weight_kg']/2000) * df['traffic_factor'] * df['vehicle_efficiency_index']
    )
    return df

def train_and_save():
    """Trains a light RF model and saves it."""
    df = generate_synthetic_data()
    X = df[['distance_km', 'load_weight_kg', 'traffic_factor', 'vehicle_efficiency_index']]
    y = df['co2_kg']
    
    model = RandomForestRegressor(n_estimators=50, max_depth=10, random_state=42)
    model.fit(X, y)
    
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

def predict_emission(distance, load, traffic, vehicle_idx):
    """
    Predicts CO2 emission.
    vehicle_idx: 0.8 (EV), 1.0 (Van), 1.5 (Truck)
    """
    if not os.path.exists(MODEL_PATH):
        train_and_save()
        
    model = joblib.load(MODEL_PATH)
    input_data = pd.DataFrame([[distance, load, traffic, vehicle_idx]], 
                              columns=['distance_km', 'load_weight_kg', 'traffic_factor', 'vehicle_efficiency_index'])
    return model.predict(input_data)[0]