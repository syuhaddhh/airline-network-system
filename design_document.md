# Design Document: Lost in the Wild



## Team

* Member 1:Nur Fadhzlin Ihtisya Binti Rosman
* Member 2:Nur Amylin Izzati Binti Mohd Ridzqan
* Member 3:Nursyuhadah Binti Md Tuah
* Member 4:Nur Atikah Fadhlina Binti Zuhamali

## 1\. Module responsibilities

* 'data\_loader.py': Loads and validates airport and flight records from 'locations.csv' and 'trails.csv' into Python dictionaries/lists, ensuring clean data before passing it to sorting, searching, and graph modules.
* 'sorting.py': Sorts airport records using Insertion Sort and Merge Sort.
* 'searching.py': Searches airport records using Linear Search and Binary Search.
* 'graph.py': Builds the undirected weighted airport network from validated data and handles flight status updates.
* 'pathfinding.py': Executes DFS, BFS, and Dijkstra's Algorithm to find reachable airports, fewest-segment routes, and lowest-cost routes.
* 'main.py': Controls the interactive command-line menu and coordinates data flow across all

## 2\. Data representation

The dataset is stored in two CSV files:



1. Airport Records ('locations.csv' — 15 records)

Each row represents a unique airport node with the following fields:

* location\_id (string): Unique airport code
* name (string): Full airport name.
* type (string): Airport role
* elevation (non-negative integer): Airport elevation value.
* risk\_level (non-negative integer): Risk rating.
* supplies (pipe-delimited `|` string or `none`): Available medical/relief supplies, parsed into a list of strings.



2\. Flight Connections ('trails.csv' — 23 records)

Each row defines a flight route between two valid airports with three non-negative numeric weights:

* source (string): Origin 'location\_id'
* destination (string): Destination 'location\_id'
* distance (non-negative float): Route distance weight.
* travel\_time (non-negative float): Route travel time weight.
* danger\_score (non-negative float): Route danger rating.
* status (string): Restricted to open or closed



## 3\. Graph representation

The airline network is modeled as an undirected weighted graph stored using an adjacency list (in python):



graph = {

&#x20;   "KUL": \[

&#x20;       {"destination": "PEN", "distance": 2.4, "travel\_time": 35.0, "danger\_score": 1.0},

&#x20;       {"destination": "BKI", "distance": 3.0, "travel\_time": 42.0, "danger\_score": 2.0},

&#x20;       ...

&#x20;   ],

&#x20;   "LBU": \[]  # Isolated airport (no open flights)

}



## 4\. Algorithm plan



|Algorithm|Purpose in System|Expected Input|Expected Output|Main Edge Cases|
|-|-|-|-|-|
|Insertion Sort|Sort airport records by name,elevation or risk\_level|Lisst of airport dicts, sort key, order(asv/desc)|Sorted list of airports|Empty list, single record, duplicate keys|
|Merge Sort|Efficiently sort larger airport datasets|List f airport dicts, sort key, order(asc/desc)|Sorted list of airports|Duplicate keys, already-sorted input|
|Linear Search|Find matching airports sequentially|List of airport dicts, sarch key, target value|List of matching airport dicts |Target not found, multiple matches|
|Binary Search|Fast search on sorted airport records|Sorted list of airport dicts, search key, target value|List of matching airport dicts|Target not found, duplicate values, unsorted input|
|DFS|Find all airports reachable from a starting airport|Graph adjancency list, starting location\_id|List of reachable airport IDs|Isolated airport, invalid start ID, cycles|
|BFS|Find the route with the fewest flights segments|Graph adjacency list, start\_id,destination\_id|Shortest path(list of IDS) and segment count|No available route|
|Djikstra|Find the lowest cost route by distance, travel\_time or danger\_score|Weighted graph, start\_id, destination\_id, weight key|Optimal path and total weight cost|No available route, isolated node, non-negative weight|




## 5\. Integration plan

1. On startup, main.py invokes data\_loader.py to load and validate locations.csv and trails.csv.

2. graph.py builds the active adjacency list containing only open flights while keeping all 15 airports as vertices.

3. The user interacts with the CLI menu (1–10) to view the graph, sort/search airports, run DFS/BFS/Dijkstra, suspend/resume flights, or run performance benchmarks.

4. Trail Closure \& Recalculation: When a flight is suspended or resumed, graph.py updates that edge's status (closed/open) and immediately rebuilds the adjacency list so subsequent DFS, BFS, and Dijkstra queries reflect the updated network availability.



## 6\. Testing plan

|Test Case|
|-|
|Load valid 'locations.csv' and 'trails.csv'|
|Missing required field|
|Duplicate 'location\_id'|
|Invalid 'status' value in trails.csv|
|Negative numeric weight in 'trails.csv'|
|Sort/search boundary with single airport or isolated node|
|Flight closure and resume|
|Sorting and searching benchmark|



## 7\. Team responsibilities

1. member 1:
-Prepared 'location.csv' and 'trails.csv'
-Implemented and tested validation rules in 'data\\\_loader.py'
-Documented design document and report.
2. member 2:
-Implemented and tested sorting and searching algorithms
-Prepared the Binary Search manual trace 
-Documented algorithm complexity and performance analysis
3. member 3:
-Implemented and tested graph operations and pathfinding algorithms
-Prepared graph/BFS/Dijkstra documentation and traces
-Analyzed the flight disruption scenario.
4. member 4:

\-Developed 'main.py' and 'generate\\\_dataset.py', integrated all modules

\-Ran 'public\\\_checker.py' and integration/performance experiments (`100`, `1,000`, `10,000` records)

\-Prepared `README.md` and system overview documentation.

