# Urban Courier Route Optimization — Project Report

## 1. Abstract

This project implements a route optimization system for an urban courier that must deliver packages to six residential addresses. The city is modeled as a weighted, undirected graph in which intersections and roads are represented as nodes and edges, respectively. The system combines **Dijkstra's shortest-path algorithm** with a **Nearest Neighbor heuristic** to produce a feasible delivery sequence. The final route, total distance, and visualizations are generated programmatically using Python and Matplotlib.

---

## 2. Introduction

Logistics and last-mile delivery are critical components of modern e-commerce. One of the most common operational challenges is deciding the order in which a courier should visit multiple delivery points so that the total travel distance (and therefore time and fuel cost) is minimized.

This project addresses that challenge through algorithmic graph theory rather than commercial map APIs. The objective is educational: to demonstrate how classical algorithms—Dijkstra and Nearest Neighbor—can be applied to a real-world routing problem and how the results can be visualized for human interpretation.

---

## 3. Problem Definition

### 3.1 Scenario
A courier starts at a central **Cargo Depot** and must visit the following six delivery addresses:

| # | Address |
|---|---------|
| 1 | Ev 1 — Atatürk Mah. |
| 2 | Ev 2 — Cumhuriyet Mah. |
| 3 | Ev 3 — Sahil Mah. |
| 4 | Ev 4 — Park Sokak |
| 5 | Ev 5 — Üniversite Cad. |
| 6 | Ev 6 — Yeni Mahalle |

### 3.2 Constraints
- The courier must visit **all six addresses** exactly once.
- The courier does **not** need to return to the depot (open route).
- Roads have **different lengths**; the objective is to minimize the total distance traveled.
- The city network contains **intermediate intersections** (e.g., Kavşak A, Meydan, Sahil Yolu) that are not delivery points but may lie on the shortest path between two delivery points.

---

## 4. Methodology

### 4.1 Graph Representation
The city is modeled as an **undirected, weighted graph** \( G = (V, E) \), where:

- \( V \): set of vertices (depot, houses, intersections)
- \( E \): set of edges (roads) with a positive real-valued weight representing distance in kilometers

The graph is built from an `EDGE_LIST` and stored as an **adjacency list** for efficient neighbor traversal.

### 4.2 Dijkstra's Algorithm
Dijkstra's algorithm is used to compute the **shortest path between any two vertices** in the graph.

**Why Dijkstra and not BFS?**
- BFS finds the shortest path in terms of the **number of edges**, assuming all edges have equal weight.
- In this project, road distances vary (e.g., 0.9 km, 2.9 km), so **edge weights are non-uniform**.
- Dijkstra handles non-negative weighted edges correctly, making it the appropriate choice.

**Pseudocode (simplified):**
```
Initialize distances to infinity, distance[start] = 0
Priority queue Q ← (0, start)
while Q is not empty:
    (d, u) ← pop_min(Q)
    if u in visited: continue
    mark u as visited
    for each neighbor v of u with weight w:
        if d + w < distance[v]:
            distance[v] ← d + w
            previous[v] ← u
            push (distance[v], v) into Q
Reconstruct path from previous[]
```

### 4.3 Nearest Neighbor Heuristic
Once the shortest-path distances between any two points are known, the delivery sequence is determined using a **greedy Nearest Neighbor strategy**:

1. Start at the depot.
2. From the current location, find the **closest unvisited delivery address** using Dijkstra.
3. Move to that address and mark it as visited.
4. Repeat until all deliveries are completed.

**Important note:** This is a **heuristic**, not an exact optimization algorithm. It does **not** guarantee the globally optimal route, but it is simple, fast, and easy to explain.

---

## 5. Implementation Details

### 5.1 Technology Stack
| Component | Technology |
|-----------|------------|
| Language | Python 3 |
| Visualization | Matplotlib |
| Data structure | Adjacency list (dict of lists) |
| Algorithms | Dijkstra (heap-optimized), Nearest Neighbor |

### 5.2 File Structure
| File | Purpose |
|------|---------|
| `kurye_6_ev.py` | Core algorithm, graph model, static image generation |
| `kurye_animasyon.py` | Animated GIF generation of the computed route |
| `requirements.txt` | Project dependencies (matplotlib) |
| `kurye_gorsel.png` | Static route visualization |
| `kurye_animasyon.gif` | Animated route visualization |

### 5.3 Key Functions
- `build_graph(edge_list)` — converts the edge list into an adjacency list.
- `dijkstra(graph, start, end)` — returns `(shortest_distance, path)`.
- `nearest_neighbor_route(graph, start, deliveries)` — returns `(route, total_distance, step_details)`.
- `draw_graph(...)` — renders the city graph and highlights the chosen route.

---

## 6. Results & Analysis

### 6.1 Computed Route
```text
Start: Kargo Merkezi
Delivery count: 6

Kargo Merkezi → Ev 1 - Atatürk Mah.      : 2.3 km
Ev 1 - Atatürk Mah. → Ev 4 - Park Sokak  : 2.6 km
Ev 4 - Park Sokak → Ev 5 - Üniversite Cad.: 2.0 km
Ev 5 - Üniversite Cad. → Ev 6 - Yeni Mah.: 2.2 km
Ev 6 - Yeni Mahalle → Ev 3 - Sahil Mah.  : 3.4 km
Ev 3 - Sahil Mah. → Ev 2 - Cumhuriyet Mah.: 2.4 km

Visit order: [Depot, Ev 1, Ev 4, Ev 5, Ev 6, Ev 3, Ev 2]
Total distance: 14.9 km
```

### 6.2 Visual Output
The static image (`kurye_gorsel.png`) displays:
- **Green square** — Cargo depot (starting point)
- **Orange circles** — Delivery addresses
- **Gray diamonds** — Road intersections
- **Gray lines** — All available roads with distance labels
- **Red arrows** — The sequence of roads the courier actually follows

The animation (`kurye_animasyon.gif`) renders the route incrementally, making it easy to follow the delivery order visually.

---

## 7. Complexity Analysis

| Operation | Complexity | Explanation |
|-----------|------------|-------------|
| Graph construction | \( O(E) \) | Single pass over the edge list |
| Dijkstra (single pair) | \( O((V + E) \log V) \) | Binary heap implementation |
| Nearest Neighbor (overall) | \( O(D \cdot (V + E) \log V) \) | One Dijkstra run per delivery step; \( D = 6 \) |
| Drawing | \( O(V + E) \) | Matplotlib rendering of nodes and edges |

With \( V = 13 \) nodes and \( E = 19 \) edges, the program runs in **well under a second** on modern hardware.

---

## 8. Limitations & Future Work

### 8.1 Current Limitations
1. **Non-optimal route guarantee** — Nearest Neighbor is greedy; it may produce a sub-optimal total distance compared to the true Traveling Salesman Problem (TSP) solution.
2. **Static graph** — Road distances and the city topology are hard-coded. Real-world traffic, one-way streets, and road closures are not modeled.
3. **Single courier** — The model does not support multiple couriers or capacity constraints.
4. **No return to depot** — The current implementation ends at the last delivery point.

### 8.2 Possible Improvements
- Replace Nearest Neighbor with an **exact TSP solver** (e.g., dynamic programming or integer linear programming) for small instances.
- Integrate a **real map API** (Google Maps, OpenStreetMap) to fetch live road distances.
- Add **time windows** to simulate customer availability constraints.
- Extend to a **multi-courier Vehicle Routing Problem (VRP)**.

---

## 9. Conclusion

This project successfully demonstrates how fundamental graph algorithms can solve a practical logistics problem. By combining Dijkstra's shortest-path algorithm with a greedy Nearest Neighbor heuristic, the system computes a reasonable delivery route for six addresses in a simulated city. The inclusion of visual and animated outputs makes the result accessible and easy to present.

---

## 10. Frequently Asked Questions (Expected Exam / Presentation Questions)

**Q1: What problem does this project solve?**  
It finds a feasible delivery route for a courier who must visit six addresses, minimizing the total travel distance.

**Q2: Why was the city modeled as a graph?**  
Graphs are the standard mathematical abstraction for networks (roads, intersections, destinations). Nodes represent locations; weighted edges represent road distances.

**Q3: Why Dijkstra and not BFS?**  
BFS assumes all edges have equal cost. Here, roads have different lengths, so Dijkstra is required to find the true shortest path by distance.

**Q4: What does the Nearest Neighbor heuristic do?**  
At each step, the courier goes to the closest unvisited delivery point. It is greedy: it optimizes locally at every step without looking ahead.

**Q5: Is the computed route guaranteed to be the shortest possible?**  
**No.** Nearest Neighbor does not guarantee optimality. It is a fast approximation. The exact solution would require solving the TSP, which is NP-hard.

**Q6: What are the intermediate nodes (Kavşak A, Meydan, etc.) for?**  
They make the city network more realistic. In real life, a courier drives through intersections to reach a destination; they do not teleport directly between houses.

**Q7: What data structure is used for the graph?**  
An **adjacency list** implemented as a Python dictionary. Each key is a city name; the value is a list of `(neighbor, distance)` tuples.

**Q8: What is the time complexity of the overall solution?**  
\( O(D \cdot (V + E) \log V) \), dominated by running Dijkstra \( D \) times (once per delivery step). For the given small graph this is negligible.

**Q9: How is the route visualized?**  
Using **Matplotlib**. A static PNG shows the full route; a GIF animation shows the courier moving step by step.

**Q10: What are the main limitations?**  
The heuristic may be sub-optimal; the graph is static and hard-coded; there is no support for multiple couriers, traffic, or time windows.

**Q11: How would you improve this in a real-world application?**  
Use a real map API for live distances, implement an exact or meta-heuristic TSP solver, add traffic data, and extend the model to multiple vehicles (VRP).

**Q12: What would happen if a delivery address were unreachable?**  
The program raises a `ValueError` and reports which addresses are unreachable, along with the partial route built so far.

**Q13: Why does the route not return to the depot?**  
The problem is defined as an **open route**. If a return were required, the last step would simply run Dijkstra from the final delivery point back to the depot.

---

*Report generated for the Advanced Python course project.*
