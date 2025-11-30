import networkx as nx
import random

# A simplified graph representing a logistics network
# Nodes are Cities/Hubs
NODES = {
    "Hub_A": (34.05, -118.24), # ~LA
    "Hub_B": (36.16, -115.13), # ~Vegas
    "Hub_C": (33.44, -112.07), # ~Phoenix
    "Hub_D": (39.73, -104.99), # ~Denver
    "Hub_E": (40.76, -111.89)  # ~Salt Lake
}

# Edges: (Source, Target, Distance_KM, Base_Traffic)
EDGES = [
    ("Hub_A", "Hub_B", 430, 1.5),
    ("Hub_B", "Hub_D", 1200, 1.1),
    ("Hub_A", "Hub_C", 600, 1.2),
    ("Hub_C", "Hub_D", 1300, 1.0),
    ("Hub_B", "Hub_E", 680, 1.3),
    ("Hub_E", "Hub_D", 850, 1.2),
]

class RouteOptimizer:
    def __init__(self):
        self.graph = nx.Graph()
        for u, v, dist, traf in EDGES:
            self.graph.add_edge(u, v, distance=dist, traffic=traf)

    def get_route(self, origin, destination, priority="balanced"):
        """
        Finds optimal route.
        Priority: 'time' (fastest), 'co2' (greenest), 'balanced'
        """
        if origin not in NODES or destination not in NODES:
            return None, [], 0

        def weight_func(u, v, d):
            edge_data = self.graph[u][v]
            dist = edge_data['distance']
            traffic = edge_data['traffic']
            
            # Simple heuristic costs
            time_cost = dist * traffic
            co2_cost = dist * (traffic * 0.5) # Stop-start traffic increases CO2
            
            if priority == "time":
                return time_cost
            elif priority == "co2":
                return co2_cost
            else:
                return (time_cost + co2_cost) / 2

        try:
            path = nx.dijkstra_path(self.graph, origin, destination, weight=weight_func)
            total_dist = 0
            for i in range(len(path)-1):
                total_dist += self.graph[path[i]][path[i+1]]['distance']
            return path, total_dist
        except nx.NetworkXNoPath:
            return None, 0