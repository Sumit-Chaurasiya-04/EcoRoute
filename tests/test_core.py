import pytest
import os
import sys
sys.path.append(os.getcwd())

from src.emission_model import predict_emission, train_and_save
from src.rl_agent import RouteOptimizer

def test_emission_prediction():
    # Ensure model file exists or create it
    if not os.path.exists("emission_model.pkl"):
        train_and_save()
    
    # Test prediction output type and sanity
    co2 = predict_emission(100, 50, 1.0, 1.0)
    assert isinstance(co2, float)
    assert co2 > 0

def test_route_optimizer():
    opt = RouteOptimizer()
    path, dist = opt.get_route("Hub_A", "Hub_B")
    
    assert path is not None
    assert len(path) >= 2
    assert dist > 0
    assert path[0] == "Hub_A"
    assert path[-1] == "Hub_B"

def test_route_optimizer_invalid():
    opt = RouteOptimizer()
    path, dist = opt.get_route("Atlantis", "Mars")
    assert path is None
    assert dist == 0