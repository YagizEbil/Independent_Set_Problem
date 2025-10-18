import argparse

def calculate_k_and_m(graph, vertex, v0):
    """
    Calculate the degree of a vertex and the number of its neighbors in the current candidate set.

    :param graph: Dictionary representing the graph adjacency list.
    :param vertex: The vertex for which the calculation is done.
    :param v0: Set of candidate vertices.
    :return: Tuple (k, m) where k is the degree and m is the number of neighbors in v0.
    """
    k = len(graph[vertex])  # Degree of the vertex in the graph
    m = len([neighbor for neighbor in graph[vertex] if neighbor in v0])  # Neighbors in v0
    return k, m

def min_max_param(graph, v0):
    """
    Find the vertex with the minimum maximum heuristic parameter (max(k, m)).

    :param graph: Dictionary representing the graph adjacency list.
    :param v0: Set of candidate vertices.
    :return: Vertex with the minimum value of max(k, m).
    """
    min_vertex = None
    min_value = float('inf')

    for vertex in v0:
        k, m = calculate_k_and_m(graph, vertex, v0)
        max_param = max(k, m)
        if max_param < min_value:
            min_value = max_param
            min_vertex = vertex

    return min_vertex

def algorithm_b(graph):
    """
    Heuristic algorithm to find the maximal independent set with an estimation of deviation.

    :param graph: Dictionary representing the graph adjacency list.
    :return: Tuple (independent_set, est) where independent_set is the MIS and est is the deviation estimate.
    """
    v0 = set(graph.keys())  # Initialize the set of all vertices
    independent_set = set()  # Initialize the independent set
    est = 0  # Estimation of deviation

    while v0:
        # Select the vertex with the minimum maximum heuristic parameter
        v0_selected = min_max_param(graph, v0)
        # Add the selected vertex to the independent set
        independent_set.add(v0_selected)
        # Calculate its degree and number of neighbors in v0
        _, neighbors_in_v0 = calculate_k_and_m(graph, v0_selected, v0)
        # Update the estimation of deviation
        est += neighbors_in_v0
        # Remove the selected vertex and its neighbors from v0
        v0 -= {v0_selected} | set(graph[v0_selected])

    return list(independent_set), est

def parse_graph_input(graph_input):
    graphs = []
    current_graph = {}
    for line in graph_input.strip().split("\n"):
        line = line.strip()
        if line.startswith("Graph"):
            if current_graph:
                graphs.append(current_graph)
                current_graph = {}
        elif line.startswith("Vertex"):
            parts = line.split(":")
            vertex = int(parts[0].split()[1])
            neighbors = list(map(int, parts[1].strip(" []").replace(",", " ").split())) if parts[1].strip() else []
            current_graph[vertex] = neighbors
    if current_graph:
        graphs.append(current_graph)
    return graphs

def main():
    parser = argparse.ArgumentParser(description="Run heuristic algorithm on a graph.")
    parser.add_argument("graph_path", type=str, help="Path to the graph input file")
    args = parser.parse_args()

    # Load the graph data
    with open(args.graph_path, "r") as file:
        graph_input = file.read()
    graphs = parse_graph_input(graph_input)

    # Run the heuristic algorithm on each graph
    data_path = "data/heuristic_solution_" + args.graph_path.split('/')[-1] + ".txt"
    with open(data_path, "w") as file:
        for i, graph in enumerate(graphs, 1):
            independent_set, est = algorithm_b(graph)
            print(f"Graph {i}: Independent Set: {sorted(independent_set)}, Estimation: {est}")
            file.write(f"Graph {i}: Independent Set: {sorted(independent_set)}, Estimation: {est}\n")

if __name__ == "__main__":
    main()

