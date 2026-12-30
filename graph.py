"""Graph construction and trail-status operations."""


def build_graph(locations: list[dict], trails: list[dict]) -> dict:
    """Build an undirected adjacency-list graph from open trails only.

    Every location must appear as a vertex, including isolated locations.
    Raise ValueError if a trail references an unknown location.
    """

    # Step 1: Create an empty graph
    graph = {}

    # Step 2: Add all locations as vertices
    for location in locations:
        location_id = location["location_id"]
        graph[location_id] = {}

    # Step 3: Check and add trails
    for trail in trails:

        source = trail["source"]
        destination = trail["destination"]

        # Check whether locations exist
        if source not in graph or destination not in graph:
            raise ValueError(
                f"Unknown location in trail: {source} - {destination}"
            )

        # Only open trails are added
        if trail["status"].lower() == "open":

            # Store three types of weights
            edge_data = {
                "distance": float(trail["distance"]),
                "travel_time": float(trail["travel_time"]),
                "danger_score": float(trail["danger_score"])
            }

            # Connect both directions (Undirected Graph)
            graph[source][destination] = edge_data
            graph[destination][source] = edge_data

    return graph


def update_trail_status(
    trails: list[dict], source: str, destination: str, status: str
) -> bool:
    """Set an undirected trail to open or closed.

    Mutate the matching trail record and return True.
    Return False if the trail does not exist.
    Raise ValueError for any other status.
    """

    # Step 1: Validate status
    status = status.strip().lower()

    if status not in ("open", "closed"):
        raise ValueError(
            "Status must be 'open' or 'closed'."
        )

    # Step 2: Search for the matching trail
    for trail in trails:

        if (
            trail["source"] == source
            and trail["destination"] == destination
        ) or (
            trail["source"] == destination
            and trail["destination"] == source
        ):

            # Step 3: Update trail status
            trail["status"] = status

            return True

    # Step 4: Trail not found
    return False

