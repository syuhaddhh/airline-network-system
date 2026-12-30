"""Lost in the Wild application entry point.

Build the complete menu-driven application here. The assessed integration work
belongs to the student team; only the module contracts are supplied.
"""

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records
from benchmark_member2 import main as run_benchmark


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
    print("9. Performance Experiment")
    print("10. Exit")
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
    print("\nAIRPORT NETWORK (GRAPH REPRESENTATION)")
    for airport, connections in graph.items():
        print(airport, ":", list(connections.keys()))
    # Main menu loop
    while True:
        display_menu()

        choice = input("Enter your choice (1-10): ")

        if choice == "1":
            print("\nDisplaying All Airports")

            for airport in locations:
                print(airport)
        
        elif choice == "2":
            print("\nSORT AIRPORTS")

            key = input(
                "Sort by (name/elevation/risk_level): "
            ).lower()

            algorithm = input(
                "Choose algorithm (insertion/merge): "
            ).lower()

            order = input(
                "Choose order (ascending/descending): "
            ).lower()

            descending = order == "descending"

            result = sort_records(
                locations,
                key,
                algorithm,
                descending
            )

            print("\nSorted Airport Records:")

            for airport in result:
                print(airport)
                
        elif choice == "3":
            print("\nSEARCH AIRPORTS")

            method = input(
                "Choose search method (linear/binary): "
            ).lower()

            key = input(
                "Search by (name/elevation/risk_level): "
            ).lower()

            target = input("Enter search value: ")

            if key == "elevation":
                target = int(target)

            if method == "linear":
                result = linear_search(locations, key, target)

            elif method == "binary":
                sorted_locations = sort_records(
                    locations, key, "merge"
                )
                result = binary_search(sorted_locations, key, target)

            else:
                print("Invalid search method.")
                continue

            if result:
                print("\nAirport Found:")
                print(result)
            else:
                print("\nAirport not found.")
                
        elif choice == "4":
            print("\nDEPTH-FIRST SEARCH (DFS)")

            start = input("Enter starting airport ID: ").upper()
            
            try:
                result = dfs(graph, start)

                if result:
                    print("\nReachable Airports:")
                    for airport in result:
                        print(airport)
                else:
                    print("No reachable airports found.")

            except ValueError as e:
                print("Error:", e)
        
                
        elif choice == "5":
            print("\nBREADTH-FIRST SEARCH (BFS)")

            start = input("Enter starting airport ID: ").upper()
            destination = input("Enter destination airport ID: ").upper()

            try:
                result = bfs_shortest_path(graph, start, destination)

                if result:
                    print("\nShortest Route (Fewest Flight Segments):")
                    print(" -> ".join(result))
                    print("Total Flight Segments:", len(result) - 1)
                else:
                    print("No route found between these airports.")

            except ValueError as e:
                print("Error:", e)
                
        elif choice == "6":
            print("\nDIJKSTRA'S SHORTEST PATH")

            start = input("Enter starting airport ID: ").upper()
            destination = input("Enter destination airport ID: ").upper()

            print("\nChoose route preference:")
            print("1. Distance")
            print("2. Travel Time")
            print("3. Danger Score")

            weight_choice = input("Enter your choice (1-3): ")

            if weight_choice == "1":
                weight = "distance"
            elif weight_choice == "2":
                weight = "time"
            elif weight_choice == "3":
                weight = "danger"
            else:
                print("Invalid choice.")
                continue
            try:
                route, cost = dijkstra(graph, start, destination, weight)

                if route:
                    print("\nBest Route:")
                    print(" -> ".join(route))
                    print("Total Cost:", cost, weight)
                else:
                    print("No route found between these airports.")

            except ValueError as e:
                print("Error:", e)

            
                
        elif choice == "7":
            print("\nSUSPEND FLIGHT")

            source = input("Enter starting airport ID: ").upper()
            destination = input("Enter destination airport ID: ").upper()

            updated = update_trail_status(
                trails, source, destination, "closed"
            )

            if updated:
                graph = build_graph(locations, trails)
                print("Flight suspended successfully!")
            else:
                print("Flight connection not found.")
                
        elif choice == "8":
            print("\nRESUME FLIGHT")

            source = input("Enter starting airport ID: ").upper()
            destination = input("Enter destination airport ID: ").upper()

            updated = update_trail_status(
                trails, source, destination, "open"
            )

            if updated:
                graph = build_graph(locations, trails)
                print("Flight resumed successfully!")
            else:
                print("Flight connection not found.")
                
        elif choice == "9":
            print("\nPERFORMANCE EXPERIMENT")
            run_benchmark()

        elif choice == "10":
            print("Thank you for using Airline Network System!")
            break

        else:
            print("Invalid choice. Please try again.")
    


if __name__ == "__main__":
    main()
