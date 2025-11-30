import streamlit as st
import folium
from streamlit_folium import st_folium
from src.rl_agent import NODES

def render_map(path=None):
    """Renders a folium map with the graph nodes and optional path."""
    m = folium.Map(location=[37.0, -115.0], zoom_start=5)
    
    # Draw Nodes
    for node, (lat, lon) in NODES.items():
        folium.Marker(
            [lat, lon], 
            popup=node, 
            icon=folium.Icon(color="green", icon="leaf")
        ).add_to(m)
        
    # Draw Path if exists
    if path:
        points = [NODES[node] for node in path]
        folium.PolyLine(points, color="blue", weight=5, opacity=0.7).add_to(m)
        
    st_folium(m, width=700, height=500)