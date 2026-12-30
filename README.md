
# Airline Network System

## Project Overview

The Airline Network System is developed for the BWS21103 Data Structure and Algorithms course. The system manages airport information, flight connections, and route planning using sorting, searching, graph traversal, and shortest-path algorithms.

## System Features

- Sort airport records by name, elevation, and risk level.
- Search for airport information.
- Identify reachable airports.
- Find routes with the fewest flight connections.
- Find optimal routes based on distance, travel time, and danger score.
- Suspend and resume flight connections.
- Recalculate routes after network changes.

## Algorithms Used

| Algorithm | Purpose |
|---|---|
| Insertion Sort | Sort airport records |
| Merge Sort | Sort airport records efficiently |
| Linear Search | Find matching airport records |
| Binary Search | Search sorted airport records |
| DFS | Identify reachable airports |
| BFS | Find routes with the fewest connections |
| Dijkstra | Find minimum-cost routes |

## Project Files

- `main.py` – Main application and menu
- `data_loader.py` – Data loading and validation
- `sorting.py` – Sorting algorithms
- `searching.py` – Searching algorithms
- `graph.py` – Graph construction and connection updates
- `pathfinding.py` – Graph traversal and pathfinding
- `public_checker.py` – System testing
- `generate_dataset.py` – Performance dataset generator
- `data/locations.csv` – Airport dataset
- `data/trails.csv` – Flight connection dataset
- `expedition_log.md` – Development and AI-use record
- `design_document.md` – System design documentation

## How to Run

1. Download and extract the repository.
2. Open the project folder in Thonny.
3. Open `main.py`.
4. Run the program and select an operation from the menu.

## Run the Checker

```bash
python public_checker.py
```

## Run the Application

```bash
python main.py
```

## Project Report and Evidence

The full project report, screenshots, and performance evaluation evidence will be added upon completion.

## Individual Contributions

To be updated with individual team members' contributions.

## AI Use and Acknowledgements

AI assistance and development activities are documented in the Expedition Log.

## Course Information

- Course: BWS21103 Data Structure and Algorithms
- Project Theme: Airline Network System
