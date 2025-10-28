import networkx as nx
import random

class NodeGraphModel:
    def __init__(self,stations_data,route_order,distances_btw_states):
        self.stations_data = stations_data
        self.route_order = route_order
        self.distances_btw_states = distances_btw_states
        self.G = nx.Graph()

        self.intra_state_min_distance = 100
        self.intra_state_max_distance = 200

        self._build_graph()
    
    def _build_graph(self):
        
        all_stations =[]
        for stations in self.stations_data.values():
            for station in stations:
                all_stations.append(station)

        self.G.add_nodes_from(all_stations)
        self._add_intra_state_edges()
        self._add_inter_state_edges()

        print(f"Graph constructed successfully: {self.G.number_of_nodes()} nodes,{self.G.number_of_edges()} edges")
        print(f"Graph type: {'connected' if nx.is_connected(self.G) else 'Disconnected'}.")
    
    def _add_intra_state_edges(self):
        for state, stations, in self.stations_data.items():
            for i in range(len(stations)):
                for j in range(i+1, len(stations)):
                    node1 = stations[i]
                    node2 = stations[j]
                    weight = random.randint(self.intra_state_min_distance,self.intra_state_max_distance)
                    self.G.add_edge(node1,node2,weight=weight,type="intra-state")
    
    def _add_inter_state_edges(self):
        num_segments = len(self.distances_btw_states)
        if len(self.route_order) != num_segments + 1:
            raise ValueError("Route order lenght must be one greater than segment(distance_btw_states) for inter city connection")
        
        for i in range(num_segments):
            state1 = self.route_order[i]
            state2 = self.route_order[i + 1]
            weight = self.distances_btw_states[i]
            source_node = self.stations_data[state1][-1]
            target_node = self.stations_data[state2][0]
            self.G.add_edge(source_node,target_node,weight=weight,type="inter-state")

    def get_graph(self):
        return self.G
    