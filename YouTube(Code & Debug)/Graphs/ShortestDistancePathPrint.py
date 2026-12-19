import heapq
import sys


def Shortest(n, m, edges):

    adj_list = [[] for _ in range(n + 1)]

    for u, v, wt in edges:
        adj_list[u].append((v, wt))
        adj_list[v].append((u, wt))

    distance = [sys.maxsize] * (n + 1)
    distance[1] = 0

    parent = [i for i in range(n + 1)]

    priority_queue = [(0, 1)]

    while priority_queue:
        dist, node = heapq.heappop(priority_queue)

        # Skip outdated entries
        if dist > distance[node]:
            continue

        for adj_node, wt in adj_list[node]:
            dist_travel = dist + wt

            if dist_travel < distance[adj_node]:
                distance[adj_node] = dist_travel

                heapq.heappush(priority_queue, (dist_travel, adj_node))

                parent[adj_node] = node

    if distance[n] == sys.maxsize:
        return [-1]

    path = []
    node = n

    while parent[node] != node:
        path.append(node)
        node = parent[node]

    path.append(1)

    return path[::-1]


n = 5
m = 7

edges = [(1, 2, 2), (1, 3, 5), (2, 3, 3), (2, 4, 4), (3, 4, 1), (3, 5, 6), (4, 5, 2)]

print(Shortest(n, m, edges))

# Building adjacency list	O(N + M)
# Dijkstra using heap	O((N + M) log N)
# Reconstructing path	O(N)
# Space	O(N + M)
