import cv2
import networkx as nx
import numpy as np
from pathlib import Path


class LRTVisualizer:
    BACKGROUND_COLOR = (0, 255, 0)
    STATION_COLOR = (0, 0, 225)
    SHORTEST_PATH_COLOR = (30, 77 , 40)
    TEXT_COLOR = (255, 255, 255)
    STATION_RADIUS = 2
    LINE_THICKNESS = 1
    

    def __init__(self, map_path, city_coords, station_data):
        self.map_path = map_path
        self.city_coords = city_coords
        self.map_img = None
        self._load_map()
        self.station_data = station_data
        self.station_to_city_map = self._build_station_to_city_map()

    def _build_station_to_city_map(self):
        station_map = {}
        for city_name, stations in self.station_data.items():
            for station in stations:
                station_map[station] = city_name
        return station_map

    def _load_map(self):
        if not self.map_path.exists():
            raise FileNotFoundError(f"Map image not found at {self.map_path}")
        self.map_img = cv2.imread(str(self.map_path), cv2.IMREAD_COLOR)
        if self.map_img is None:
            raise IOError(f"Failed to load map image from {self.map_path}")
        self.map_img = np.copy(self.map_img)
    
    def _get_station_coords(self,station_code):
        
        state_name = self.station_to_city_map.get(station_code)
        if not state_name:
            raise ValueError(f"Station code '{station_code}' not found in station data.")
        if state_name not in self.city_coords:
            raise ValueError(f"Coordinates for state '{state_name}' (from station '{station_code}') not found in coordinates data.")
        return self.city_coords[state_name]

    

    def draw_graph_nodes(self,image, stations):
        for station in stations:
            try:
                x,y = self._get_station_coords(station)
                cv2.circle(image, (x,y), self.STATION_RADIUS, self.STATION_COLOR, -1)
                cv2.putText(image, station, (x + 8, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.TEXT_COLOR, 1)
            except KeyError as e:
                print(f"Skipping station '{station}': {e}")
                continue
            return image

    def draw_shortest_path(self,image,path):
            if len(path) < 2:
                return image
            for i in range(len(path) - 1):
                start_station = path[i]
                end_station = path[i + 1]
                try:
                    start_pt = self._get_station_coords(start_station)
                    end_pt = self._get_station_coords(end_station)
                    cv2.line(image, start_pt, end_pt, self.SHORTEST_PATH_COLOR, self.LINE_THICKNESS + 1)
                    cv2.circle(image, start_pt, self.STATION_RADIUS, self.SHORTEST_PATH_COLOR, -1)
                    cv2.circle(image, end_pt, self.STATION_RADIUS, self.SHORTEST_PATH_COLOR, -1)
                except KeyError as e:
                    print(f"Skipping path segment '{start_station}' to '{end_station}': {e}")
                    continue
            return image
    
    def visualize_route(self, path_result, stations):
        if self.map_img is None:
            raise ValueError("Map image not loaded.")
        
        vis_img = np.copy(self.map_img)
        vis_img = self.draw_graph_nodes(vis_img, stations)

        if path_result.get("success", False):
            path = path_result["path"]
            vis_img = self.draw_shortest_path(vis_img, path)
            title = f"Shortest Path: {path_result['start_node']} -> {path_result['end_node']} | Distance: {path_result['distance']:.2f} km"
        else:
            title = "MAP: Stations Plotted (Path Failed)"
        cv2.imshow(title, vis_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
