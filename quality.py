import matplotlib.pyplot as plt

# Function to parse the brute force file
def parse_bruteforce(file_path):
    bruteforce_data = {}
    with open(file_path, 'r') as file:
        for line in file:
            if "Largest Maximal Independent Set" in line:
                try:
                    parts = line.strip().split(":")
                    graph_num = int(parts[0].split()[1])
                    independent_set = eval(parts[-1].strip())
                    bruteforce_data[graph_num] = independent_set
                except (IndexError, ValueError, SyntaxError):
                    print(f"Skipping malformed line in bruteforce file: {line}")
    return bruteforce_data

# Function to parse the heuristic file
def parse_heuristic(file_path):
    heuristic_data = {}
    with open(file_path, 'r') as file:
        for line in file:
            if "Independent Set" in line:
                try:
                    parts = line.strip().split(", Estimation:")
                    graph_info = parts[0].split(": Independent Set:")
                    graph_num = int(graph_info[0].split()[1])
                    independent_set = eval(graph_info[1].strip())
                    estimation = int(parts[1].strip())
                    heuristic_data[graph_num] = (independent_set, estimation)
                except (IndexError, ValueError, SyntaxError):
                    print(f"Skipping malformed line in heuristic file: {line}")
    return heuristic_data

# Compare the two solutions
def compare_solutions(bruteforce, heuristic):
    differences = []
    correct_count = 0
    total_graphs = len(bruteforce)
    
    for graph_num in bruteforce.keys():
        brute_set = bruteforce[graph_num]
        heur_set, estimation = heuristic.get(graph_num, ([], 0))
        if len(brute_set) == len(heur_set):
            correct_count += 1
        else:
            differences.append((graph_num, brute_set, heur_set, estimation))
    
    correctness_percentage = (correct_count / total_graphs) * 100
    return differences, correctness_percentage

# Parse files
correctness_percentages = []
for i in range(10, 24):
    bruteforce_data = parse_bruteforce(f"data/bruteforce_solution_random_graphs_30_{i}_0.5.txt.txt")
    heuristic_data = parse_heuristic(f"data/heuristic_solution_random_graphs_30_{i}_0.5.txt.txt")

# Compare results
    differences, correctness_percentage = compare_solutions(bruteforce_data, heuristic_data)

# Display differences
    if differences:
        print("Differences found:")
        for graph_num, brute_set, heur_set, estimation in differences:
            print(f"Graph {graph_num}:")
            print(f"  Brute Force Set: {brute_set}")
            print(f"  Heuristic Set:  {heur_set}")
            print(f"  Estimation:     {estimation}")
    else:
        print("No differences found.")
    
    #add correctness percentage to a array
    correctness_percentages.append(correctness_percentage)
 
 #Plot the correctness percentage
plt.figure(figsize=(10, 6))
plt.plot(range(10, 24), correctness_percentages, marker='o', linestyle='-', label='Correctness Percentage')
plt.title('Correctness Percentage Comparison')
plt.xlabel('Max Vertices')
plt.ylabel('Correctness Percentage')
plt.grid(True)
plt.savefig('correctness_percentage_graph.png')
plt.show()
