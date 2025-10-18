import argparse
import time
import numpy as np
from itertools import chain, combinations
from scipy.stats import t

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

def compute_confidence_interval(times, confidence=0.95):
    mean = np.mean(times)
    sem = np.std(times, ddof=1) / np.sqrt(len(times))
    t_value = t.ppf((1 + confidence) / 2, len(times) - 1)
    margin_of_error = t_value * sem
    return mean, mean - margin_of_error, mean + margin_of_error

def main():
    parser = argparse.ArgumentParser(description="Run brute force algorithm on a graph and compute confidence intervals for runtime.")
    parser.add_argument("graph_path", type=str, help="Path to the graph input file")
    parser.add_argument("--runs", type=int, default=20, help="Number of runs for runtime measurement")
    parser.add_argument("--confidence", type=float, default=0.95, help="Confidence level for the interval (default: 0.95)")
    args = parser.parse_args()

    # Load the graph data
    with open(args.graph_path, "r") as file:
        graph_input = file.read()
    graphs = parse_graph_input(graph_input)

    # Run the algorithm multiple times and compute confidence intervals for runtime
    data_path = "data/bruteforce_solution_" + args.graph_path.split('/')[-1] + ".txt"
    with open(data_path, "w") as file:
        for i, graph in enumerate(graphs, 1):
            runtimes = []
            for _ in range(args.runs):
                start_time = time.time()
                _ = find_largest_maximal_independent_set(graph)
                end_time = time.time()
                runtimes.append(end_time - start_time)
            
            mean, lower, upper = compute_confidence_interval(runtimes, confidence=args.confidence)
            print(f"Graph {i}: Mean Runtime: {mean:.6f}s, {args.confidence*100:.1f}% Confidence Interval: [{lower:.6f}s, {upper:.6f}s]")
            file.write(f"Graph {i}: Mean Runtime: {mean:.6f}s, {args.confidence*100:.1f}% Confidence Interval: [{lower:.6f}s, {upper:.6f}s]\n")

if __name__ == "__main__":
    main()