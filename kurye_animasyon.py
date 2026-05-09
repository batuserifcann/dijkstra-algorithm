import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import kurye_6_ev as ke


def route_segments_from_steps(step_details):
    segments = []
    for _, _, _, path in step_details:
        for from_city, to_city in zip(path, path[1:]):
            segments.append((from_city, to_city))
    return segments


def draw_animated_graph(graph, positions, route, step_details, output_file="kurye_animasyon.gif"):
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
            ax.text(
                (x1 + x2) / 2,
                (y1 + y2) / 2,
                f"{ke.format_distance(distance)} km",
                fontsize=8,
                color="#34495e",
                ha="center",
                va="center",
                bbox=dict(boxstyle="round,pad=0.18", fc="#fffdf5", ec="#c9c1ae", lw=0.6),
                zorder=5,
            )

    for city, (x, y) in positions.items():
        if city == route[0]:
            ax.scatter(x, y, color="#2a9d8f", edgecolor="white", linewidth=2, s=220, marker="s", zorder=8)
        elif city in ke.DELIVERIES:
            ax.scatter(x, y, color="#f77f00", edgecolor="white", linewidth=2, s=190, zorder=8)
        else:
            ax.scatter(x, y, color="#6c757d", edgecolor="white", linewidth=1.5, s=95, marker="D", zorder=8)
        ax.text(
            x,
            y + 0.35,
            ke.SHORT_LABELS[city],
            fontsize=9,
            fontweight="bold",
            ha="center",
            color="#1f2933",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#d6d0c4", lw=0.7),
            zorder=9,
        )

    ax.set_title("Şehir İçi Kurye Rota Animasyonu", fontsize=15, fontweight="bold")
    ax.text(0.1, -2.75, "Her karede kurye bir sonraki eve doğru ilerler.", fontsize=10)
    segments = route_segments_from_steps(step_details)
    route_line, = ax.plot([], [], color="#d62828", linewidth=3.2, zorder=6)
    current_point, = ax.plot([], [], "o", color="#d62828", markersize=10, zorder=10)

    def init():
        route_line.set_data([], [])
        current_point.set_data([], [])
        return route_line, current_point

    def update(frame):
        if frame == 0:
            start_x, start_y = positions[route[0]]
            current_point.set_data([start_x], [start_y])
            return route_line, current_point

        x_vals = []
        y_vals = []
        for from_city, to_city in segments[:frame]:
            x1, y1 = positions[from_city]
            x2, y2 = positions[to_city]
            x_vals.extend([x1, x2])
            y_vals.extend([y1, y2])
        route_line.set_data(x_vals, y_vals)

        _, last_city = segments[frame - 1]
        current_x, current_y = positions[last_city]
        current_point.set_data([current_x], [current_y])
        return route_line, current_point

    ani = FuncAnimation(fig, update, frames=len(segments) + 1, init_func=init, blit=True, repeat=False)
    writer = PillowWriter(fps=1)
    ani.save(output_file, writer=writer)
    plt.close()


def main():
    route, _, step_details = ke.nearest_neighbor_route(ke.GRAPH, ke.START_CITY, ke.DELIVERIES)
    draw_animated_graph(ke.GRAPH, ke.POSITIONS, route, step_details)
    print("Animasyon kaydedildi: kurye_animasyon.gif")


if __name__ == "__main__":
    main()
