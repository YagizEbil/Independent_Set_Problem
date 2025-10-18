import random
import os
import argparse

# Create the data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

def is_connected(graph, num_vertices):
    """ Check if all nodes in the graph are reachable from the first node using BFS """
    if num_vertices == 0:
        return True  # An empty graph is trivially connected
    visited = set()
    queue = [0]  # Start BFS from the first vertex
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            queue.extend(graph[node])
    return len(visited) == num_vertices

def generate_and_visualize_random_graphs(sample_size, max_vertices, all_max, density=0.5):
    """
    Generates multiple graphs with random vertex counts up to a specified maximum,
    and returns a string describing each graph's connections and connectivity status.
    
    Args:
        sample_size (int): The number of graphs to generate.
        max_vertices (int): The maximum number of vertices any graph can have.
        density (float): A value between 0 and 1 determining the likelihood of creating an edge.
    
    Returns:
        str: A string containing the description of all graphs.
    """
    output = []
    for graph_index in range(sample_size):
        num_vertices = random.randint(1, max_vertices)  # Determine the number of vertices for the graph
        if all_max:
            num_vertices = max_vertices
        graph = {i: [] for i in range(num_vertices)}  # Dictionary to store graph connections
        
        for v1 in range(num_vertices):
            for v2 in range(v1 + 1, num_vertices):
                add_edge = random.random() < density  # Use density to determine edge creation
                if add_edge:
                    graph[v1].append(v2)  # Add connection to graph
                    graph[v2].append(v1)  # Since it's an undirected graph

        # Check if the graph is connected
        connected = is_connected(graph, num_vertices)
        connectivity_status = "Connected" if connected else "Unconnected"

        # Accumulate graph's connections and connectivity status
        graph_output = f"Graph {graph_index + 1} ({connectivity_status}):\n"
        for vertex, connections in graph.items():
            graph_output += f"  Vertex {vertex}: {connections}\n"
        output.append(graph_output)

    return "\n".join(output)  # Join all graph descriptions into a single string

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate and visualize random graphs.")
    parser.add_argument("sample_size", type=int, help="The number of graphs to generate.")
    parser.add_argument("max_vertices", type=int, help="The maximum number of vertices any graph can have.")
    parser.add_argument("density", type=float, help="A value between 0 and 1 determining the likelihood of creating an edge.")
    args = parser.parse_args()
    
    #Max vertice > 0
    if args.max_vertices <= 0:
        print("Max vertices must be greater than 0.")
        exit(1)

    with open(f"data/random_graphs_{args.sample_size}_{args.max_vertices}_{args.density}.txt", "w") as file:
        file.write(generate_and_visualize_random_graphs(args.sample_size, args.max_vertices, True, args.density))