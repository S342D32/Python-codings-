def dfs(node, stack, visited, adj_list):
    visited[node] = 1

    for adj_node, weight in adj_list[node]:
        if visited[adj_node] == 0:
            dfs(adj_node, stack, visited, adj_list)

    stack.append(node)


def shortestInDirected(V, E, edges):
    adj_list = [[] for _ in range(V)]

    for u, v, weight in edges:
        adj_list[u].append([v, weight])

    stack = []
    visited = [0] * V

    for i in range(V):
        if visited[i] == 0:
            dfs(i, stack, visited, adj_list)

    distance = [float("inf")] * V
    distance[0] = 0

    while stack:
        node = stack.pop()

        if distance[node] != float("inf"):
            for adj_node, weight in adj_list[node]:
                new_dist = distance[node] + weight

                if new_dist < distance[adj_node]:
                    distance[adj_node] = new_dist

    for i in range(V):
        if distance[i] == float("inf"):
            distance[i] = -1

    return distance
V = 6
E = 7

edges = [(0, 1, 2), (0, 4, 1), (1, 2, 3), (4, 2, 2), (4, 5, 4), (2, 3, 6), (5, 3, 1)]

print(shortestInDirected(V, E, edges))