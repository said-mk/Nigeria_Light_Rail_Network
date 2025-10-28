import networkx as nx

class ShortestPathFinder:
    def __init__(self, graph):
        self.graph = graph

    def find_shortest_path(self, start_node, end_node):
        if start_node not in self.graph or end_node not in self.graph:
            raise ValueError(f"Error: One or both nodes ('{start_node}', '{end_node}') do not exist in the graph.")


        try:
            path  = nx.dijkstra_path(self.graph, start_node, end_node,weight='weight')
            distance = nx.dijkstra_path_length(self.graph, start_node, end_node,weight='weight')

            return{
                "start_node": start_node,
                "end_node": end_node,
                "path": path,
                "distance": distance,
                "success": True

            }
        except nx.NetworkXNoPath:
            return {
              "start_node": start_node,
              "end_node": end_node,
              "path": None,
              "distance": float('inf'),
              "success": False,
              "message": f"No path exists between '{start_node}' and '{end_node}'."
          }
        except Exception as e:
            print(f"An error occurred while finding the shortest path: {e}")
            return None
        
    def display_result(self,result):
        if result is None:
            return
        
        print("\n"+"="*50)
        print(f"| SHORTEST PATH SIMULATION: {result['start_node']} ->{result['end_node']}")
        print('='*50)

        if result["success"]:
            print(f"TOTAL DISTANCE: {result['distance']:.2f} km")
            print(f"PATH (Total {len(result['path'])} stops):")
            path_str = "->".join(result['path'])
            print(f"  {path_str}")

            print("Route Distances:")
            path_nodes  = result['path']
            for i in range(len(path_nodes) -1):
                a = path_nodes[i]
                b = path_nodes[i+1]
                weight = self.graph.get_edge_data(a,b)['weight']
                print(f"  {a} -> {b}: {weight:.2f} km")
        else:
            print(f"STATUS: FAILED. {result.get('message', 'path finding failed.')}")
        print("="*50 + "\n")