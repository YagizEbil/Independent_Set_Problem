# Maximum Independent Set Benchmarking

## Project Overview

This repository houses the code and data for our CS301 project on benchmarking algorithms for the Maximum Independent Set (MIS) problem on undirected graphs. The work combines synthetic graph generation, exact and heuristic solvers, confidence interval analysis, and automated testing to quantify both runtime performance and solution quality.

## Features

- **Random Graph Generator**: `createrandom.py` produces connected and disconnected graphs at configurable densities for controlled experimentation.
- **Exact Baseline**: `algorithms/bruteforce.py` enumerates all vertex subsets to find the true MIS for each test graph.
- **Heuristic Solver**: `algorithms/heuristic.py` implements a degree-based greedy MIS heuristic with deviation estimates.
- **Confidence Intervals**: Scripts in `algorithms/` rerun each solver to report statistical runtime bounds via Student's *t* distribution.
- **Performance Harness**: `perftest.cpp` automates dataset creation, solver execution, and runtime logging for batches of graphs.
- **Quality Analysis**: `quality.py` contrasts heuristic solutions against brute force results and plots correctness trends.
- **Visualization Assets**: Generated plots such as `correctness_percentage_graph.png` and `performance_comparison_graph.png` summarize the findings, and `Performance_Analysis_Algorithms.pptx` presents the study.

## Repository Structure

```
Independent_Set_Problem/
├── algorithms/
│   ├── bruteforce.py                  # Exhaustive MIS solver
│   ├── heuristic.py                   # Greedy MIS heuristic (Algorithm B)
│   ├── bruteforce_confidence_interval.py
│   └── heuristic_confidence_interval.py
├── data/                              # Generated graphs, solver outputs, and presentation assets
├── perftest.cpp                       # Batch runner for performance experiments
├── boxtests.cpp                       # White/black-box regression driver
├── createrandom.py                    # Random graph generator
├── quality.py                         # Correctness comparison + plotting
├── perf.py                            # Runtime visualization utility
├── correctness_percentage_graph.png   # Heuristic accuracy over graph sizes
├── performance_comparison_graph.png   # Runtime comparison figure
├── test.ipynb                         # Notebook for ad-hoc exploration
├── CS301_Project_Final_Report_Group_109.pdf
└── README.md
```

## Getting Started

1. **Clone the Repository**
   ```bash
   git clone https://github.com/YagizEbil/CS301_project.git
   cd CS301_project
   ```
2. **Install Python Dependencies**
   ```bash
   pip install matplotlib numpy scipy
   ```
3. **(Optional) Build C++ Utilities**
   ```bash
   g++ -std=c++17 perftest.cpp -o perftest
   g++ -std=c++17 boxtests.cpp -o boxtests
   ```

## Reproducing the Experiments

- **Generate Graph Datasets**
  ```bash
  python3 createrandom.py 30 20 0.5
  ```
  This creates `data/random_graphs_30_20_0.5.txt`, containing 30 graphs with up to 20 vertices and 50 % edge density.

- **Run the Brute Force Solver**
  ```bash
  python3 algorithms/bruteforce.py data/random_graphs_30_20_0.5.txt
  ```
  Solver outputs are saved alongside console logs in `data/bruteforce_solution_random_graphs_30_20_0.5.txt.txt`.

- **Run the Heuristic Solver**
  ```bash
  python3 algorithms/heuristic.py data/random_graphs_30_20_0.5.txt
  ```

- **Collect Runtime Statistics**
  ```bash
  ./perftest           # Requires the dataset and compiles if not already built
  python3 perf.py      # Produces performance_comparison_graph.png
  ```

- **Assess Solution Quality**
  ```bash
  python3 quality.py   # Generates correctness_percentage_graph.png
  ```

- **Estimate Runtime Confidence Intervals**
  ```bash
  python3 algorithms/bruteforce_confidence_interval.py data/random_graphs_30_20_0.5.txt --runs 30
  python3 algorithms/heuristic_confidence_interval.py data/random_graphs_30_20_0.5.txt --runs 30
  ```

- **Run Box Tests**
  ```bash
  ./boxtests
  ```
  Exercises both solvers against a set of white-box and black-box scenarios to validate edge-case handling.

## Notebook and Reports

- `test.ipynb` contains interactive experiments for exploratory analysis.
- `CS301_Project_Final_Report_Group_109.pdf` and `Performance_Analysis_Algorithms.pptx` summarize methodology, results, and conclusions.

## Authors

- [Salih Kaya](https://github.com/Salihmaya)
- [Kadir Yağız Ebil](https://github.com/YagizEbil)

## License

The licensing terms for this project have not been specified. Please contact the author for clarification before reuse or redistribution.
