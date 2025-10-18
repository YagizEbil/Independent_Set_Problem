import argparse
from itertools import chain, combinations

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

def is_independent_set(graph, subset):
    for v in subset:
        for neighbor in graph[v]:
            if neighbor in subset:
                return False
    return True

def find_largest_maximal_independent_set(graph):
    vertices = set(graph.keys())
    all_subsets = chain.from_iterable(combinations(vertices, r) for r in range(len(vertices) + 1))
    largest_mis = set()
    
    for subset in all_subsets:
        subset_set = set(subset)
        if is_independent_set(graph, subset_set) and len(subset_set) > len(largest_mis):
            largest_mis = subset_set
    
    return largest_mis

def main():
    parser = argparse.ArgumentParser(description="Run brute force algorithm on a graph.")
    parser.add_argument("graph_path", type=str, help="Path to the graph input file")
    args = parser.parse_args()

    # Load the graph data
    with open(args.graph_path, "r") as file:
        graph_input = file.read()
    graphs = parse_graph_input(graph_input)

    # Run the brute force algorithm on each graph
    data_path = "data/bruteforce_solution_" + args.graph_path.split('/')[-1] + ".txt"
    with open(data_path, "w") as file:
        for i, graph in enumerate(graphs, 1):
            largest_mis = find_largest_maximal_independent_set(graph)
            print(f"Graph {i}: Largest Maximal Independent Set: {sorted(largest_mis)}")
            file.write(f"Graph {i}: Largest Maximal Independent Set: {sorted(largest_mis)}\n")

if __name__ == "__main__":
    main()