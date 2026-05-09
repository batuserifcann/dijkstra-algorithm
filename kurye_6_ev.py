import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from heapq import heappop, heappush
from matplotlib.lines import Line2D


START_CITY = "Kargo Merkezi"
DELIVERIES = [
    "Ev 1 - Atatürk Mah.",
    "Ev 2 - Cumhuriyet Mah.",
    "Ev 3 - Sahil Mah.",
    "Ev 4 - Park Sokak",
    "Ev 5 - Üniversite Cad.",
    "Ev 6 - Yeni Mahalle",
]

EDGE_LIST = [
    ("Kargo Merkezi", "Kavşak A", 1.2),
    ("Kargo Merkezi", "Kavşak B", 1.8),
    ("Kavşak A", "Ev 1 - Atatürk Mah.", 1.1),
    ("Kavşak A", "Meydan", 1.4),
    ("Meydan", "Ev 2 - Cumhuriyet Mah.", 0.9),
    ("Meydan", "Kavşak C", 1.3),
    ("Kavşak C", "Ev 3 - Sahil Mah.", 1.0),
    ("Kavşak C", "Sahil Yolu", 1.5),
    ("Sahil Yolu", "Ev 6 - Yeni Mahalle", 0.9),
    ("Kavşak B", "Ev 4 - Park Sokak", 1.0),
    ("Kavşak B", "Park Yolu", 1.2),
    ("Park Yolu", "Ev 5 - Üniversite Cad.", 1.0),
    ("Park Yolu", "Sahil Yolu", 1.7),
    ("Ev 1 - Atatürk Mah.", "Ev 4 - Park Sokak", 2.6),
    ("Ev 2 - Cumhuriyet Mah.", "Ev 3 - Sahil Mah.", 2.4),
    ("Ev 4 - Park Sokak", "Ev 5 - Üniversite Cad.", 2.0),
    ("Ev 5 - Üniversite Cad.", "Ev 6 - Yeni Mahalle", 2.2),
    ("Ev 2 - Cumhuriyet Mah.", "Park Yolu", 2.9),
]

POSITIONS = {
    "Kargo Merkezi": (1.0, 1.0),
    "Kavşak A": (2.5, 2.4),
    "Kavşak B": (2.5, -0.6),
    "Meydan": (4.6, 2.8),
    "Kavşak C": (6.4, 2.2),
    "Park Yolu": (5.0, -0.9),
    "Sahil Yolu": (7.6, 0.4),
    "Ev 1 - Atatürk Mah.": (2.6, 4.2),
    "Ev 2 - Cumhuriyet Mah.": (5.0, 4.4),
    "Ev 3 - Sahil Mah.": (8.2, 3.3),
    "Ev 4 - Park Sokak": (2.8, -2.2),
    "Ev 5 - Üniversite Cad.": (5.8, -2.4),
    "Ev 6 - Yeni Mahalle": (8.9, -0.7),
}

SHORT_LABELS = {
    "Kargo Merkezi": "Depo",
    "Kavşak A": "Kavşak A",
    "Kavşak B": "Kavşak B",
    "Meydan": "Meydan",
    "Kavşak C": "Kavşak C",
    "Park Yolu": "Park Yolu",
    "Sahil Yolu": "Sahil Yolu",
    "Ev 1 - Atatürk Mah.": "Ev 1\nAtatürk Mah.",
    "Ev 2 - Cumhuriyet Mah.": "Ev 2\nCumhuriyet Mah.",
    "Ev 3 - Sahil Mah.": "Ev 3\nSahil Mah.",
    "Ev 4 - Park Sokak": "Ev 4\nPark Sokak",
    "Ev 5 - Üniversite Cad.": "Ev 5\nÜniversite Cad.",
    "Ev 6 - Yeni Mahalle": "Ev 6\nYeni Mahalle",
}


def format_distance(distance):
    return f"{distance:g}"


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
        choices = []
        for candidate in sorted(remaining):
            distance, path = dijkstra(graph, current_city, candidate)
            choices.append((distance, candidate, path))

        best_distance, best_city, best_path = min(choices, key=lambda item: (item[0], item[1]))
        if best_distance == float("inf"):
            error = ValueError(f"Ulaşılamayan teslimat noktası var: {remaining}")
            error.route = route
            error.total_distance = total_distance
            error.step_details = step_details
            raise error

        step_details.append((current_city, best_city, best_distance, best_path))
        total_distance += best_distance
        route.append(best_city)
        current_city = best_city
        remaining.remove(best_city)

    return route, total_distance, step_details


def draw_graph(graph, positions, route, step_details, output_file="kurye_gorsel.png"):
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_facecolor("#f7f3e8")
    ax.set_xlim(0, 10)
    ax.set_ylim(-3.2, 5.4)
    ax.set_xticks(range(0, 11))
    ax.set_yticks(range(-3, 6))
    ax.grid(color="#dfd8c8", linewidth=0.7)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    for spine in ax.spines.values():
        spine.set_visible(False)

    drawn_edges = set()
    for city, neighbors in graph.items():
        x1, y1 = positions[city]
        for neighbor, distance in neighbors:
            edge = tuple(sorted((city, neighbor)))
            if edge in drawn_edges:
                continue
            drawn_edges.add(edge)
            x2, y2 = positions[neighbor]
            ax.plot([x1, x2], [y1, y2], color="#aeb4ba", linewidth=4.5, zorder=1)
            ax.plot([x1, x2], [y1, y2], color="white", linewidth=2.8, zorder=2)
            mid_x = (x1 + x2) / 2
            mid_y = (y1 + y2) / 2
            ax.text(
                mid_x,
                mid_y,
                f"{format_distance(distance)} km",
                fontsize=8,
                color="#34495e",
                ha="center",
                va="center",
                bbox=dict(boxstyle="round,pad=0.18", fc="#fffdf5", ec="#c9c1ae", lw=0.6),
                zorder=5,
            )

    for _, _, _, path in step_details:
        for from_city, to_city in zip(path, path[1:]):
            x1, y1 = positions[from_city]
            x2, y2 = positions[to_city]
            ax.annotate(
                "",
                xy=(x2, y2),
                xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color="#d62828", lw=3.2, shrinkA=12, shrinkB=12),
                zorder=6,
            )

    for city, (x, y) in positions.items():
        if city == START_CITY:
            ax.scatter(x, y, color="#2a9d8f", edgecolor="white", linewidth=2, s=220, marker="s", zorder=8)
        elif city in DELIVERIES:
            ax.scatter(x, y, color="#f77f00", edgecolor="white", linewidth=2, s=190, zorder=8)
        else:
            ax.scatter(x, y, color="#6c757d", edgecolor="white", linewidth=1.5, s=95, marker="D", zorder=8)
        ax.text(
            x,
            y + 0.35,
            SHORT_LABELS[city],
            fontsize=9,
            fontweight="bold",
            ha="center",
            color="#1f2933",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#d6d0c4", lw=0.7),
            zorder=9,
        )

    legend_items = [
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#2a9d8f", markersize=12, label="Kargo merkezi"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#f77f00", markersize=12, label="Teslimat evi"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor="#6c757d", markersize=9, label="Kavşak / ana yol noktası"),
        Line2D([0], [0], color="#d62828", lw=3, label="Seçilen rota"),
        Line2D([0], [0], color="#aeb4ba", lw=4, label="Şehir yolları"),
    ]
    ax.legend(handles=legend_items, loc="lower left", frameon=True, framealpha=0.95)
    ax.set_title("Şehir İçi Kurye Rota Optimizasyonu - 6 Eve Teslimat", fontsize=15, fontweight="bold")
    ax.text(0.1, -2.75, "Kırmızı oklar kuryenin izlediği sırayı, yol üstündeki etiketler mesafeyi gösterir.", fontsize=10)
    plt.tight_layout()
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
    print(f"Teslimat sayısı: {len(DELIVERIES)}")
    for from_city, to_city, distance, path in step_details:
        print(f"{from_city} -> {to_city}: {format_distance(distance)} km | Yol: {' -> '.join(path)}")
    print(f"Ziyaret sırası: {route}")
    print(f"Toplam mesafe: {format_distance(total_distance)} km")
    draw_graph(GRAPH, POSITIONS, route, step_details)
    print("Görsel kaydedildi: kurye_gorsel.png")


if __name__ == "__main__":
    main()
