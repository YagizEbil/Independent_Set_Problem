#include <iostream>
#include <cstdlib>
#include <chrono>
#include <iomanip>
#include <fstream>
#include <sstream>
#include <vector>
#include <cmath> // For sqrt

using namespace std;
using namespace std::chrono;

// Function to compute mean
double compute_mean(const vector<double>& data) {
    double sum = 0.0;
    for (double value : data) {
        sum += value;
    }
    return sum / data.size();
}

// Function to compute standard deviation
double compute_standard_deviation(const vector<double>& data, double mean) {
    double sum_squared_diff = 0.0;
    for (double value : data) {
        sum_squared_diff += pow(value - mean, 2);
    }
    return sqrt(sum_squared_diff / (data.size() - 1)); // Sample standard deviation
}

void generategraph(int sample_size, int max_vertices, float density) {
    ostringstream stream;
    stream << fixed << setprecision(1) << density;
    string density_str = stream.str();
    string graph_command = "python3 createrandom.py " + to_string(sample_size) + " " + to_string(max_vertices) + " " + density_str;
    cout << graph_command << endl;
    system(graph_command.c_str());
}

void testbruteforce(int sample_size, int max_vertices, float density) {
    ostringstream stream;
    stream << fixed << setprecision(1) << density;
    string density_str = stream.str();
    string graph_data = "data/random_graphs_" + to_string(sample_size) + "_" + to_string(max_vertices) + "_" + density_str + ".txt";
    string time_command = "time python3 algorithms/bruteforce.py " + graph_data;
    system(time_command.c_str());
}

void testheuristic(int sample_size, int max_vertices, float density) {
    ostringstream stream;
    stream << fixed << setprecision(1) << density;
    string density_str = stream.str();
    string graph_data = "data/random_graphs_" + to_string(sample_size) + "_" + to_string(max_vertices) + "_" + density_str + ".txt";
    string time_command = "time python3 algorithms/heuristic.py " + graph_data;
    system(time_command.c_str());
}

int main() {
    int max_vertices = 0;
    float density = 0;
    int sample = 0;
    sample = 30, density = 0.5;

    vector<double> bruteforce_times;
    vector<double> heuristic_times;

    ofstream output_file("performance_file_bruteforce.txt");
    for (max_vertices = 10; max_vertices < 25; max_vertices++) {
        generategraph(sample, max_vertices, density);
        auto start = high_resolution_clock::now();
        testbruteforce(sample, max_vertices, density);
        auto stop = high_resolution_clock::now();
        auto bruteforce = duration_cast<milliseconds>(stop - start);
        double avg_runtime = static_cast<double>(bruteforce.count()) / sample;
        bruteforce_times.push_back(avg_runtime);
        cout << "Bruteforce runtime: " << avg_runtime << " ms" << endl;
        output_file << "Bruteforce runtime: " << avg_runtime << " ms" << endl;
    }

    ofstream output_file2("performance_file_heuristic.txt");
    for (max_vertices = 10; max_vertices < 25; max_vertices++) {
        

        auto start = high_resolution_clock::now();
        testheuristic(sample, max_vertices, density);
        auto stop = high_resolution_clock::now();
        auto heuristic = duration_cast<milliseconds>(stop - start);
        double avg_runtime = static_cast<double>(heuristic.count()) / sample;
        heuristic_times.push_back(avg_runtime);
        cout << "Heuristic runtime: " << avg_runtime << " ms" << endl;
        output_file2 << "Heuristic runtime: " << avg_runtime << " ms" << endl;
    }

    // Confidence interval calculation
    double bruteforce_mean = compute_mean(bruteforce_times);
    double bruteforce_sd = compute_standard_deviation(bruteforce_times, bruteforce_mean);
    double bruteforce_sm = bruteforce_sd / sqrt(bruteforce_times.size());
    double t_value = 2.093; // Approximate value for 95% confidence with sample size ~20
    double bruteforce_ci_low = bruteforce_mean - t_value * bruteforce_sm;
    double bruteforce_ci_high = bruteforce_mean + t_value * bruteforce_sm;

    double heuristic_mean = compute_mean(heuristic_times);
    double heuristic_sd = compute_standard_deviation(heuristic_times, heuristic_mean);
    double heuristic_sm = heuristic_sd / sqrt(heuristic_times.size());
    double heuristic_ci_low = heuristic_mean - t_value * heuristic_sm;
    double heuristic_ci_high = heuristic_mean + t_value * heuristic_sm;

    return 0;
}