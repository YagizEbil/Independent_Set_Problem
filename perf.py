import numpy as np
import matplotlib.pyplot as plt

def plot_performance(file_1, file_2):
    """
    Reads performance data for both brute force and heuristic methods and generates a comparison graph.

    :param file_1: Path to the brute force performance file
    :param file_2: Path to the heuristic performance file
    """
    try:
        # Parse brute force data
        with open(file_1, 'r') as bf_file:
            bf_lines = bf_file.readlines()

        x_values_bf = []  # max_vertices
        y_values_bf = []  # Average runtime for brute force

        for idx, line in enumerate(bf_lines):
            if "Bruteforce runtime:" in line:
                runtime = float(line.split(":")[1].strip().split()[0])
                y_values_bf.append(runtime)
                x_values_bf.append(idx + 10)  # Assuming max_vertices starts at 15

        # Parse heuristic data
        with open(file_2, 'r') as h_file:
            h_lines = h_file.readlines()

        x_values_h = []  # max_vertices
        y_values_h = []  # Average runtime for heuristic

        for idx, line in enumerate(h_lines):
            if "Heuristic runtime:" in line:
                runtime = float(line.split(":")[1].strip().split()[0])
                y_values_h.append(runtime)
                x_values_h.append(idx + 10)  # Assuming max_vertices starts at 15

        # Fit a polynomial curve to the data
        degree = 2  # Degree of the polynomial
        coefficients_bf = np.polyfit(x_values_bf, y_values_bf, degree)
        polynomial_bf = np.poly1d(coefficients_bf)
        x_fit_bf = np.linspace(min(x_values_bf), max(x_values_bf), 100)
        y_fit_bf = polynomial_bf(x_fit_bf)

        coefficients_h = np.polyfit(x_values_h, y_values_h, degree)
        polynomial_h = np.poly1d(coefficients_h)
        x_fit_h = np.linspace(min(x_values_h), max(x_values_h), 100)
        y_fit_h = polynomial_h(x_fit_h)

        label1 = 'Fitted curve (Bruteforce)' + ' ' + str(coefficients_bf)
        label2 = 'Fitted line (Heuristic)' + ' ' + str(coefficients_h)
        # Plot the graph
        plt.figure(figsize=(10, 6))
        plt.plot(x_values_bf, y_values_bf, marker='o', linestyle='-', label='Bruteforce Runtime')
        plt.plot(x_fit_bf, y_fit_bf, label= label1, color='blue')
        plt.plot(x_values_h, y_values_h, marker='s', linestyle='--', label='Heuristic Runtime')
        plt.plot(x_fit_h, y_fit_h, label=label2, color='red')
        plt.title('Algorithm Performance Comparison')
        plt.xlabel('Max Vertices')
        plt.ylabel('Average Runtime (ms)')
        plt.grid(True)
        plt.legend()
        plt.savefig('performance_comparison_graph.png')  # Save the graph as a file
        plt.show()

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Paths to performance files
    file_1 = "performance_file_bruteforce.txt"
    file_2 = "performance_file_heuristic.txt"
    plot_performance(file_1, file_2)