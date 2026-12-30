"""Graph traversal and pathfinding algorithms."""

from collections import deque
import heapq


VALID_WEIGHTS = {
    "distance",
    "travel_time",
    "danger_score"
}


def _check_vertex(graph, airport_id):
    """Check whether an airport exists in the graph."""

    if airport_id not in graph:
        raise ValueError(f"Unknown airport: {airport_id}")
    

def dfs(graph: dict, start: str) -> list[str]:
    """Return vertices reachable from start using DFS.

    Raise ValueError if start is not in the graph.
    """

    # Check starting airport
    _check_vertex(graph, start)

    visited = set()
    result = []
    stack = [start]

    while stack:

        current = stack.pop()

        if current not in visited:

            visited.add(current)
            result.append(current)

            # Visit neighbouring airports
            neighbours = list(graph[current].keys())

            for neighbour in reversed(neighbours):

                if neighbour not in visited:
                    stack.append(neighbour)

    return result


def bfs_shortest_path(
    graph: dict, start: str, destination: str
) -> list[str]:
    """Return a path with the fewest edges using BFS.

    Return [] when destination is unreachable.
    Raise ValueError if either endpoint is absent.
    """

    # Check both airports
    _check_vertex(graph, start)
    _check_vertex(graph, destination)

    # Same starting and destination airport
    if start == destination:
        return [start]

    # Initialize FIFO queue
    queue = deque([start])

    visited = {start}

    # Store predecessor
    predecessor = {start: None}

    while queue:

        current = queue.popleft()

        # Explore neighbouring airports
        for neighbour in graph[current]:

            if neighbour not in visited:

                visited.add(neighbour)
                predecessor[neighbour] = current

                # Destination found
                if neighbour == destination:

                    path = []
                    current_node = destination

                    # Reconstruct path
                    while current_node is not None:

                        path.append(current_node)
                        current_node = predecessor[current_node]

                    path.reverse()

                    return path

                queue.append(neighbour)

    # Destination unreachable
    return []


def dijkstra(
    graph: dict,
    start: str,
    destination: str,
    weight: str = "distance",
) -> tuple[list[str], float]:
    """Return minimum-cost path and total cost using Dijkstra.

    Supported weights:
    distance, travel_time, danger_score.

    Return ([], float('inf')) if unreachable.
    """

    # Validate starting and destination airports
    _check_vertex(graph, start)
    _check_vertex(graph, destination)

    # Validate weight option
    if weight not in VALID_WEIGHTS:
        raise ValueError(
            "Weight must be distance, travel_time, "
            "or danger_score."
        )
    
    # Validate all edge weights
    for airport in graph:
        for edge_data in graph[airport].values():

            edge_cost = float(edge_data[weight])

            if edge_cost < 0:
                raise ValueError(
                    "Dijkstra does not support negative weights."
                )

    # Initialize distances
    distances = {
        airport: float("inf")
        for airport in graph
    }

    # Store predecessor
    previous = {
        airport: None
        for airport in graph
    }

    distances[start] = 0.0

    # Initialize priority queue
    priority_queue = [(0.0, start)]

    while priority_queue:

        current_cost, current = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if current_cost > distances[current]:
            continue

        # Destination reached
        if current == destination:
            break

        # Check neighbouring airports
        for neighbour, edge_data in graph[current].items():

            edge_cost = float(edge_data[weight])
            new_cost = current_cost + edge_cost

            # Check whether a shorter path is found
            if new_cost < distances[neighbour]:

                distances[neighbour] = new_cost

                previous[neighbour] = current

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbour)
                )

    # Check unreachable destination
    if distances[destination] == float("inf"):
        return [], float("inf")

    # Reconstruct complete path
    path = []
    current = destination

    while current is not None:

        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[destination]


# ==========================================================
# 4. PATH COST
# ==========================================================

def path_cost(
    graph: dict, path: list[str], weight: str
) -> float:
    """Calculate total weight along a valid path.

    Return 0.0 for zero or one vertex.
    Raise ValueError for invalid connections or weight.
    """

    # Validate weight
    if weight not in VALID_WEIGHTS:
        raise ValueError(
            "Weight must be distance, travel_time, "
            "or danger_score."
        )

    # Empty or single-airport path
    if len(path) <= 1:
        return 0.0

    total_cost = 0.0

    # Check every airport exists
    for airport in path:
        _check_vertex(graph, airport)

    # Calculate total path cost
    for index in range(len(path) - 1):

        source = path[index]
        destination = path[index + 1]

        # Check connection exists
        if destination not in graph[source]:
            raise ValueError(
                f"No open flight from {source} to {destination}."
            )

        # Add selected weight
        total_cost += float(
            graph[source][destination][weight]
        )

    return total_cost
