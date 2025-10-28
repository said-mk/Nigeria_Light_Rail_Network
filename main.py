import sys
import argparse
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve()
sys.path.append(str(PROJECT_ROOT))

from src.dataloader import LRTDataLoader
from src.graph.node_graph_model import NodeGraphModel
from src.visualization.lrt_visualizer import LRTVisualizer
from src.graph.shortest_path import ShortestPathFinder
from src.visualization.visualize_networkx_graph import visualize_networkx_graph

def  load_data():
    config_path = PROJECT_ROOT.parent / "config" / "lrt_config.json"
    coord_path = PROJECT_ROOT.parent / "data" / "city_coordinates.csv"

    data_loader = LRTDataLoader(config_path, coord_path)
    
    station_data = data_loader.get_stations_data()
    route_order, distances_btw_states = data_loader.get_route()
    city_coords = data_loader.get_city_coords()

    all_stations = [station for stations in station_data.values() for station in stations]
    return station_data, route_order, distances_btw_states, city_coords, all_stations

def setup_graph(station_data,route_order,distances_btw_states):
    graph_model = NodeGraphModel(
        station_data,
        route_order,
        distances_btw_states)
    return graph_model.get_graph()

def run_shortest_path_simulation(G,start_node,end_node,city_coords, station_data,all_stations):
    MAP_FILE = PROJECT_ROOT.parent / "data" / "Nigerian_map.png"
    print(f"... Running shortest path from {start_node} to {end_node} ...")
    path_finder = ShortestPathFinder(G)
    path_result = path_finder.find_shortest_path(start_node,end_node)

    path_finder.display_result(path_result)

    print("... Visualizing Route ...")
    if path_result and path_result.get("success"):
        try:
            visualizer = LRTVisualizer(
                map_path=MAP_FILE,
                city_coords=city_coords,
                station_data=station_data
                )
            visualizer.visualize_route(path_result, all_stations)
        except FileNotFoundError:
            print(f"Map file not found at {MAP_FILE}. Skipping visualization.")
    else:
        print("Pathfinding was unsuccessful. Visualization skipped.")

def run_graph_visualization(G):
    print("... Visualizing Node Graph Model ...")
    visualize_networkx_graph(G)


def main():
    parser = argparse.ArgumentParser(
        description="Nigeria Light Rail Transit Shortest Path Simulation"
    )
    command_group = parser.add_mutually_exclusive_group(required=True)
    command_group.add_argument(
        "--route",
        nargs=2,
        metavar=("START_NODE", "END_NODE"),
        help="Find shortest path between START_NODE and END_NODE",
    )
    
    command_group.add_argument(
        "--visualize-graph",
        action="store_true",
        help='Visualize the abstract structure of the entire weighted node graph.',
    )

    args = parser.parse_args()

    try:
        station_data, route_order, distances_btw_states, city_coords, all_stations = load_data()
        rail_graph = setup_graph(station_data, route_order, distances_btw_states)

        if args.route:
            start_node, end_node = args.route
            run_shortest_path_simulation(
                rail_graph,
                start_node.upper(),
                end_node.upper(),
                city_coords,
                station_data,
                all_stations
            )
        elif args.visualize_graph:
            run_graph_visualization(rail_graph)
    except Exception as e:
        print(f"\n[CRITICAL FAILURE] Application encountered an error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
            
