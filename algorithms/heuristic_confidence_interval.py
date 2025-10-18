import argparse
import time
import numpy as np
from scipy.stats import t

def calculate_k_and_m(graph, vertex, v0):
    k = len(graph[vertex])
    m = len([neighbor for neighbor in graph[vertex] if neighbor in v0])
    return k, m

def min_max_param(graph, v0):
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
    v0 = set(graph.keys())
    independent_set = set()
    est = 0

    while v0:
        v0_selected = min_max_param(graph, v0)
        independent_set.add(v0_selected)
        _, neighbors_in_v0 = calculate_k_and_m(graph, v0_selected, v0)
        est += neighbors_in_v0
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

def compute_confidence_interval(times, confidence=0.95):
    mean = np.mean(times)
    sem = np.std(times, ddof=1) / np.sqrt(len(times))
    t_value = t.ppf((1 + confidence) / 2, len(times) - 1)
    margin_of_error = t_value * sem
    return mean, mean - margin_of_error, mean + margin_of_error

def main():
    parser = argparse.ArgumentParser(description="Run heuristic algorithm on a graph and compute confidence intervals for runtime.")
    parser.add_argument("graph_path", type=str, help="Path to the graph input file")
    parser.add_argument("--runs", type=int, default=20, help="Number of runs for runtime measurement")
    parser.add_argument("--confidence", type=float, default=0.95, help="Confidence level for the interval (default: 0.95)")
    args = parser.parse_args()

    # Load the graph data
    with open(args.graph_path, "r") as file:
        graph_input = file.read()
    graphs = parse_graph_input(graph_input)

    # Run the algorithm multiple times and compute confidence intervals for runtime
    data_path = "data/heuristic_solution_" + args.graph_path.split('/')[-1] + ".txt"
    with open(data_path, "w") as file:
        for i, graph in enumerate(graphs, 1):
            runtimes = []
            for _ in range(args.runs):
                start_time = time.time()
                _ = algorithm_b(graph)
                end_time = time.time()
                runtimes.append(end_time - start_time)
            
            mean, lower, upper = compute_confidence_interval(runtimes, confidence=args.confidence)
            print(f"Graph {i}: Mean Runtime: {mean:.6f}s, {args.confidence*100:.1f}% Confidence Interval: [{lower:.6f}s, {upper:.6f}s]")
            file.write(f"Graph {i}: Mean Runtime: {mean:.6f}s, {args.confidence*100:.1f}% Confidence Interval: [{lower:.6f}s, {upper:.6f}s]\n")

if __name__ == "__main__":
    main()