"""Basit rota optimizasyonu: Dijkstra + Nearest Neighbor."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from heapq import heappop, heappush


START_CITY = "Okul"
DELIVERIES = ["Kafe", "Market", "Kütüphane", "Park"]

EDGE_LIST = [
    ("Okul", "Kafe", 2),
    ("Okul", "Market", 6),
    ("Okul", "Park", 9),
    ("Kafe", "Market", 2),
    ("Kafe", "Kütüphane", 4),
    ("Market", "Kütüphane", 1),
    ("Market", "Park", 3),
    ("Kütüphane", "Park", 2),
    ("Kafe", "Yurt", 7),
    ("Park", "Yurt", 4),
]

POSITIONS = {
    "Okul": (0, 0),
    "Kafe": (1, 2),
    "Market": (3, 1),
    "Kütüphane": (2, 4),
    "Park": (5, 3),
    "Yurt": (4, 0),
}


def build_graph(edge_list):
    graph = {}
    for city1, city2, distance in edge_list:
        graph.setdefault(city1, []).append((city2, distance))
        graph.setdefault(city2, []).append((city1, distance))
    for city in graph:
        graph[city].sort(key=lambda item: item[0])
    return graph


GRAPH = build_graph(EDGE_LIST)


def dijkstra(graph, start, end):
    if start not in graph or end not in graph:
        return float("inf"), []

    distances = {city: float("inf") for city in graph}
    previous = {city: None for city in graph}
    distances[start] = 0
    queue = [(0, start)]
    visited = set()

    while queue:
        current_distance, current_city = heappop(queue)
        if current_city in visited:
            continue
        visited.add(current_city)

        if current_city == end:
            break

        for neighbor, weight in graph.get(current_city, []):
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_city
                heappush(queue, (new_distance, neighbor))

    if distances[end] == float("inf"):
        return float("inf"), []

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return distances[end], path


def nearest_neighbor_route(graph, start, deliveries):
    if not deliveries:
        return [start], 0, []

    remaining = list(deliveries)
    route = [start]
    step_details = []
    total_distance = 0
    current_city = start

    while remaining:
        best_choice = None

        for candidate in sorted(remaining):
            distance, _ = dijkstra(graph, current_city, candidate)
            choice = (distance, candidate)
            if best_choice is None or choice < best_choice:
                best_choice = choice

        if best_choice is None or best_choice[0] == float("inf"):
            error = ValueError(f"Ulaşılamayan teslimat noktası var: {remaining}")
            error.route = route
            error.total_distance = total_distance
            error.step_details = step_details
            raise error

        best_distance, best_city = best_choice

        step_details.append((current_city, best_city, best_distance))
        total_distance += best_distance
        route.append(best_city)
        current_city = best_city
        remaining.remove(best_city)

    return route, total_distance, step_details


def draw_graph(graph, positions, final_route, output_file="rota_gorsel.png"):
    plt.figure(figsize=(6, 4))

    drawn_edges = set()
    for city, neighbors in graph.items():
        x1, y1 = positions[city]
        for neighbor, _ in neighbors:
            edge = tuple(sorted((city, neighbor)))
            if edge in drawn_edges:
                continue
            drawn_edges.add(edge)
            x2, y2 = positions[neighbor]
            plt.plot([x1, x2], [y1, y2], color="gray", linewidth=0.8, zorder=1)

    for from_city, to_city in zip(final_route, final_route[1:]):
        x1, y1 = positions[from_city]
        x2, y2 = positions[to_city]
        plt.plot([x1, x2], [y1, y2], color="red", linewidth=2.5, zorder=2)

    for city, (x, y) in positions.items():
        plt.scatter(x, y, color="black", s=35, zorder=3)
        plt.text(x + 0.08, y + 0.08, city, fontsize=9)

    plt.axis("off")
    plt.savefig(output_file, dpi=150, bbox_inches="tight")
    plt.close()


def main():
    try:
        route, total_distance, step_details = nearest_neighbor_route(GRAPH, START_CITY, DELIVERIES)
    except ValueError as e:
        print(e)
        route = getattr(e, "route", [START_CITY])
        total_distance = getattr(e, "total_distance", 0)
        step_details = getattr(e, "step_details", [])

    print(f"Başlangıç: {START_CITY}")
    for from_city, to_city, distance in step_details:
        print(f"{from_city} -> {to_city}: {distance} km")
    print(f"Teslimat sırası: {route}")
    print(f"Toplam mesafe: {total_distance} km")
    draw_graph(GRAPH, POSITIONS, route)


if __name__ == "__main__":
    main()
