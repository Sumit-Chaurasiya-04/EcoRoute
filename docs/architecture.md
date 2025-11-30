# Architecture

## Overview
EcoRoute follows a modular Monolith architecture using Python.

## Components

1. **Frontend (Streamlit):**
   - Renders HTML/JS.
   - Handles user state (`st.session_state`).
   - Visualizes maps using `folium`.

2. **Backend Logic (src/):**
   - **RL Agent:** Uses `NetworkX` for graph management. Can be swapped for `stable-baselines3` if environment complexity increases.
   - **Emission Model:** `scikit-learn` Random Forest. Wrapped behind a function `predict_emission`. To swap models, only change `src/emission_model.py`.
   - **Knowledge Base:** `sentence-transformers`. Encodes text to vectors and uses Cosine Similarity.

3. **Data Persistence:**
   - **SQLite:** Stores simple relational data (Shipment logs).
   - **File System:** Stores trained `.pkl` models.

## Swapping Models
To switch from `RandomForest` to a Neural Network:
1. Update `src/emission_model.py`.
2. Ensure the `predict_emission` function signature remains `(dist, load, traffic, vehicle) -> float`.
3. Retrain and save the new artifact.