import matplotlib.pyplot as plt
import networkx as nx

def visualize_networkx_graph(G):
    """Visualize the weighted node graph using Matplotlib."""

    pos = nx.spring_layout(G) # add seed for reproducibility eg. pos = nx.spring_layout(G, seed=2025)

    edge_labels = {(u, v): int(d['weight']) for u, v, d in G.edges(data=True)}

    plt.figure(figsize=(15, 10))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color='lightblue',
        node_size=500,
        alpha=0.8
    )

    inter_edges = [(u, v) for u, v, data in G.edges(data=True) if data.get('type') == 'inter-state']
    intra_edges = [(u, v) for u, v, data in G.edges(data=True) if data.get('type') == 'intra-state']

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=intra_edges,
        width=1,
        alpha=0.8,
        edge_color='blue',
        label='Intra-state Connections'
    )

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=inter_edges,
        width=2,
        alpha=0.8,
        edge_color='orange',
        label='Inter-state Connections'
    )

    # Draw edge labels (weights)
    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels,
        font_size=7,
        font_color='black',
    )

    
    plt.title("Nigeria LRT Network: Weighted Graph Topology (Abstract View)", fontsize=16)
    plt.axis('off')
    plt.legend()
    plt.show()
