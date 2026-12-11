import heapq


def dijkstra(graph, start, goal):
    distances = {start: 0}
    parents = {}
    heap = [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance > distances[node]:
            continue
        if node == goal:
            break
        for neighbour, weight in graph[node].items():
            candidate = distance + weight
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                parents[neighbour] = node
                heapq.heappush(heap, (candidate, neighbour))
    if goal not in distances:
        return None, []
    path = [goal]
    while path[-1] != start:
        path.append(parents[path[-1]])
    return distances[goal], path[::-1]


def main():
    roads = {
        "Склад": {"A": 4, "B": 2},
        "A": {"C": 5},
        "B": {"A": 1, "C": 8, "D": 10},
        "C": {"D": 2, "Клієнт": 6},
        "D": {"Клієнт": 3},
        "Клієнт": {},
        "Острів": {},
    }
    for target in ("Клієнт", "Острів"):
        length, route = dijkstra(roads, "Склад", target)
        if length is None:
            print(f"{target}: маршруту немає")
        else:
            print(f"{target}: {' -> '.join(route)}, довжина {length} км")


if __name__ == "__main__":
    main()
