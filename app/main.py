import streamlit as st
import pandas as pd
import os
import sys

# Add project root to path
sys.path.append(os.getcwd())

from src.emission_model import predict_emission
from src.rl_agent import RouteOptimizer, NODES
from src.database import init_db, log_shipment, get_all_shipments
from src.knowledge_base import semantic_search
from app.ui_components import render_map

st.set_page_config(page_title="EcoRoute", page_icon="🌱", layout="wide")

# Initialize DB on load
if "db_init" not in st.session_state:
    init_db()
    st.session_state["db_init"] = True

# --- SIDEBAR ---
st.sidebar.title("🌱 EcoRoute")
mode = st.sidebar.radio("Navigate", ["Route Optimizer", "Dashboard", "AI Assistant"])
guided_mode = st.sidebar.checkbox("🎓 Guided Mode", value=False)

if guided_mode:
    st.sidebar.info("Guided Mode is ON. Look for blue info boxes explaining the tech.")

# --- PAGE: ROUTE OPTIMIZER ---
if mode == "Route Optimizer":
    st.title("🚚 Carbon-Smart Logistics Planner")
    
    if guided_mode:
        st.info("Here we combine **Graph Algorithms** (pathfinding) with a **Random Forest Regressor** (emission prediction).")

    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Shipment Details")
        origin = st.selectbox("Origin", list(NODES.keys()))
        dest = st.selectbox("Destination", list(NODES.keys())[::-1])
        load_kg = st.slider("Load Weight (kg)", 10, 1000, 100)
        vehicle_type = st.selectbox("Vehicle", ["Electric Van (Index 0.8)", "Standard Van (Index 1.0)", "Heavy Truck (Index 1.5)"])
        vehicle_idx = float(vehicle_type.split("Index ")[1].replace(")", ""))
        
        priority = st.radio("Optimization Goal", ["co2", "time", "balanced"])
        
        if st.button("Optimize Route"):
            optimizer = RouteOptimizer()
            path, dist = optimizer.get_route(origin, dest, priority)
            
            if path:
                # Predict Emissions for this specific route setup
                # Assume average traffic factor of 1.5 for calculation
                co2_pred = predict_emission(dist, load_kg, 1.5, vehicle_idx)
                
                st.success(f"Route Found: {' -> '.join(path)}")
                st.metric("Total Distance", f"{dist} km")
                st.metric("Predicted CO2 Output", f"{co2_pred:.2f} kg", delta_color="inverse")
                
                # Save to DB
                log_shipment(origin, dest, vehicle_type, dist, co2_pred, priority)
                st.toast("Route logged to database!")
                
                st.session_state['last_path'] = path
            else:
                st.error("No path found.")

    with col2:
        path = st.session_state.get('last_path', None)
        render_map(path)

# --- PAGE: DASHBOARD ---
elif mode == "Dashboard":
    st.title("📊 Sustainability Reporting")
    
    df = get_all_shipments()
    
    if df.empty:
        st.warning("No shipment data found. Go to 'Route Optimizer' and plan a trip first!")
    else:
        st.dataframe(df)
        
        # Simple stats
        total_co2 = df['predicted_co2_kg'].sum()
        st.metric("Total Carbon Footprint (All Time)", f"{total_co2:.2f} kg")
        
        # Download
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "Download CSV for Power BI/Excel",
            csv,
            "ecoroute_report.csv",
            "text/csv"
        )
        
        if guided_mode:
            st.info("Use the 'Download' button to get raw data. You can import this into the provided Power BI template.")

# --- PAGE: AI ASSISTANT ---
elif mode == "AI Assistant":
    st.title("🤖 Eco-Bot Assistant")
    st.markdown("Ask questions about carbon regulations, taxes, or sustainability strategies.")
    
    if guided_mode:
        st.info("This uses `sentence-transformers` locally to perform semantic search on a knowledge base text file. No OpenAI API required.")

    query = st.text_input("Your Question:", "What is Scope 3 emission?")
    
    if query:
        with st.spinner("Searching knowledge base..."):
            results = semantic_search(query)
            
        st.subheader("Relevant Answers:")
        for score, text in results:
            st.markdown(f"> **{text}**")
            st.caption(f"Relevance Score: {score:.4f}")