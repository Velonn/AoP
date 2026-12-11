from collections import deque


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    order = [node]
    for neighbour in graph[node]:
        if neighbour not in visited:
            order += dfs(graph, neighbour, visited)
    return order


def main():
    graph = [[1, 2], [3, 4], [5], [], [5], []]
    print("Для обходу графу ушир:")
    for node in bfs(graph, 0):
        print(f"BFS відвідано: {node}")
    print("\nДля пошуку углиб:")
    for node in dfs(graph, 0):
        print(f"DFS відвідано: {node}")


if __name__ == "__main__":
    main()
