import json
import pandas as pd
from pathlib import Path

class LRTDataLoader:
    
    def __init__(self, config_path, coord_path):


        self.config_path = config_path
        self.coord_path = coord_path

        # Initialize empty dictionaries to hold configuration and city coordinates
        self._config_data = {}
        self._city_coords = {}

        # Load data from the provided paths upon initialization
        self._load_config()
        self._load_coords()
    
    def _load_config(self):
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found at: {self.config_path}")
        
        print(f"Loading configuration from {self.config_path}...")
        with open(self.config_path, 'r') as f:
            self._config_data = json.load(f)
        print("configuration loaded successfully.")
    
    def _load_coords(self):

        if not self.coord_path.exists():
            raise FileNotFoundError(f"Coordinates file not found at: {self.coord_path}")
        
        print(f"Loading coordinates from {self.coord_path}...")

        try: 
            df = pd.read_csv(self.coord_path)
        except Exception as e:
            raise ValueError(f"Error reading coordinates CSV: {e}")

        
        # validate  required  columns
        required_cols = {"City","X_Coord","Y_Coord"}
        if not required_cols.issubset(df.columns):
            raise KeyError(f"Missing required columns in coordinates CSV. Expected: {required_cols}", f"Found: {set(df.columns)}")
        
        # drop rows with missing values
        df = df.dropna(subset=required_cols)

        df["X_Coord"] = pd.to_numeric(df["X_Coord"], errors='coerce')
        df["Y_Coord"] = pd.to_numeric(df["Y_Coord"], errors='coerce')
        # drop rows with missing values
        df = df.dropna(subset=["X_Coord", "Y_Coord"])

        # Build city coordinates dictionary
        self._city_coords = {
            row["City"]: (int(row["X_Coord"]), int(row["Y_Coord"]))
            for _, row in df.iterrows()
        }
        print("Coordinates loaded successfully.")   
    
    def get_stations_data(self):
        return self._config_data.get("stations_per_state", {})
    
    def get_city_coords(self):
        return self._city_coords
    
    def get_route(self):
        route_data = self._config_data.get("route", {})
        route = route_data.get("route_order", [])
        distances = route_data.get("distances_btw_states", [])
        return route, distances
