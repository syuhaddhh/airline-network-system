"""Lost in the Wild application entry point.

Build the complete menu-driven application here. The assessed integration work
belongs to the student team; only the module contracts are supplied.
"""

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records


def display_menu() -> None:
    """Display the team-designed command menu."""
    print("\n===================================")
    print("       AIRLINE NETWORK SYSTEM")
    print("===================================")
    print("1. Display All Airports")
    print("2. Sort Airports")
    print("3. Search Airports")
    print("4. DFS - Explore Connected Airports")
    print("5. BFS - Find Fewest Flight Segments")
    print("6. Dijkstra - Find Lowest Cost Route")
    print("7. Suspend Flight")
    print("8. Resume Flight")
    print("9. Exit")
    print("===================================")
    


def main() -> None:
    """Load the data and coordinate all project operations."""
    # Load airport and flight data
    locations = load_locations("locations.csv")
    trails = load_trails("trails.csv")

    # Build the airport network
    graph = build_graph(locations, trails)

    print("Airline Network System Started Successfully!")
    print("Total Airports:", len(locations))
    print("Total Flights:", len(trails))
    # Main menu loop
    while True:
        display_menu()

        choice = input("Enter your choice (1-9): ")

        if choice == "1":
            print("\nDisplaying All Airports")

            for airport in locations:
                print(airport)

        elif choice == "9":
            print("Thank you for using Airline Network System!")
            break

        else:
            print("Invalid choice. Please try again.")
    


if __name__ == "__main__":
    main()

