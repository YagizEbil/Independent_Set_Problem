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

int main(){
    int max_vertices = 0;
    float density = 0;

    // White Box Tests
    cout << "White Box Testing" << endl;

    // Test case 1: Normal execution path
    cout << "Test Case 1: Normal Execution Path" << endl;
    generategraph(10, 5, 0.3); // Expected: Command executed without errors
    testbruteforce(10, 5, 0.3);
    testheuristic(10, 5, 0.3);

    // Test case 2: Edge path (density = 0)
    cout << "Test Case 2: Edge Path (Density = 0)" << endl;
    generategraph(10, 5, 0.0); // Expected: Command executed without errors
    testbruteforce(10, 5, 0.0);
    testheuristic(10, 5, 0.0);

    // Test case 3: Edge path (density = 1)
    cout << "Test Case 3: Edge Path (Density = 1)" << endl;
    generategraph(10, 5, 1.0); // Expected: Command executed without errors
    testbruteforce(10, 5, 1.0);
    testheuristic(10, 5, 1.0);

    // Test case 4: Invalid density
    cout << "Test Case 4: Invalid Density (-0.5)" << endl;
    try {
        generategraph(10, 5, -0.5); // Expected: Exception or error handling
    } catch (const exception& e) {
        cout << "Caught exception: " << e.what() << endl;
    }

    // Test case 5: Invalid max_vertices (zero or negative)
    cout << "Test Case 5: Invalid Max Vertices (Zero or Negative)" << endl;
    try {
        generategraph(10, 0, 0.5); // Expected: Exception or error handling
    } catch (const exception& e) {
        cout << "Caught exception: " << e.what() << endl;
    }

    try {
        generategraph(10, -5, 0.5); // Expected: Exception or error handling
    } catch (const exception& e) {
        cout << "Caught exception: " << e.what() << endl;
    }
    
    // Black Box Tests
    cout << "Black Box Testing" << endl;

    // Test case 1: Valid input values
    cout << "Test Case 1: Valid Input" << endl;
    generategraph(10, 5, 0.5);
    testbruteforce(10, 5, 0.5);
    testheuristic(10, 5, 0.5);

    // Test case 2: Minimum boundary values
    cout << "Test Case 2: Minimum Boundary Values" << endl;
    generategraph(1, 1, 0.0);
    testbruteforce(1, 1, 0.0);
    testheuristic(1, 1, 0.0);

    // Test case 3: Maximum boundary values
    cout << "Test Case 3: Maximum Boundary Values" << endl;
    generategraph(100, 100, 1.0);
    //testbruteforce(100, 100, 1.0); // Takes long time but computes
    testheuristic(100, 100, 1.0);

    // Test case 4: Invalid input (negative sample size)
    cout << "Test Case 4: Invalid Input (Negative Sample Size)" << endl;
    try {
        generategraph(-1, 10, 0.5);
    } catch (const exception& e) {
        cout << "Caught exception: " << e.what() << endl;
    }

    // Test case 5: Invalid input (density out of range)
    cout << "Test Case 5: Invalid Input (Density Out of Range)" << endl;
    try {
        generategraph(10, 10, -0.5);
        generategraph(10, 10, 1.5);
    } catch (const exception& e) {
        cout << "Caught exception: " << e.what() << endl;
    }

    return 0;
}