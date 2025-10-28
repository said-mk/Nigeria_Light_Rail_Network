# Nigeria_Light_Rail_Network
# Optimizing Nigeria’s National Light Rail Network: An AI Blueprint

This is an inspired and self-made project, developed/simulated for the Federal Ministry of Transportation, Nigeria.
Proposing a scalable AI-powered blueprint for Light Rail Transit (LRT) network optimization across Nigeria’s 10 most strategic states.
The core model uses graph theory to simulate optimal connectivity and shortest path routing.

## States & Proposed LRT Anchor Points
```
"stations_per_state": {
    "Lagos": ["LA1", "LA2", "LA3"],
    "Ondo": ["OD1", "OD2", "OD3"],
    "Edo": ["ED1", "ED2", "ED3"],
    "Kano": ["KN1", "KN2", "KN3"],
    "Abuja": ["FC1", "FC2", "FC3"],
    "Rivers": ["RV1", "RV2", "RV3"],
    "Kaduna": ["KD1", "KD2", "KD3"],
    "Enugu": ["EN1", "EN2", "EN3"],
    "Borno": ["BO1", "BO2", "BO3"],
    "Bauchi": ["BA1", "BA2", "BA3"]
  },
```
## 🎯 Key Features Implemented

The model focuses on core infrastructure planning and predictive routing:

1.  **Modular Data Architecture:** Static configuration and pixel-based geographic data are separated into a JSON and a CSV files, managed by a dedicated `LRTDataLoader`.
2.  **Weighted Node Graph:** A **NetworkX** graph of 30 LRT anchor points (3 per state) is constructed. Edges are weighted by approximate distance (km).
    * **Intra-State Edges:** Random weights (100–200 km) for local connections.
    * **Inter-State Edges:** Fixed weights based on approximate distance between state.
3.  **Shortest Path Simulation:** Implements **Dijkstra's Algorithm** for intelligent routing between any two stations (e.g., LA1 to KN3).
4.  **OpenCV Visualization:** Displays the network topology and the simulated shortest path routes overlaid on a map of Nigeria.

## 💻 How to Run Simulations

Use the central **`main.py`** script with command-line arguments to execute different tasks.

### 1. Run Shortest Path Simulation (Terminal + OpenCV Map)

Simulate the optimal route between a starting station and an ending station.

```bash
# Example: Find the shortest route from Lagos Station 1 to Kano Station 3
python main.py --route LA1 KN3
python main.py --visualize-graph
```

## Contact
- E-mail: saidmk365@gmail.com
- LinkedIn: https://www.linkedin.com/in/saidmk/
