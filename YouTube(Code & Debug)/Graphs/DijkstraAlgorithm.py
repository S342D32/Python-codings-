import heapq


def dijkstraAlgorithm(V, edges, src):
    adj_list = [[] for _ in range(V)]

    # Build adjacency list
    for u, v, weight in edges:
        adj_list[u].append((v, weight))

    distance = [float("inf")] * V
    distance[src] = 0

    priority_queue = [(0, src)]

    while priority_queue:
        curr_dist, node = heapq.heappop(priority_queue)

        # Skip outdated heap entries
        if curr_dist > distance[node]:
            continue

        for adj_node, weight in adj_list[node]:
            new_dist = curr_dist + weight

            if new_dist < distance[adj_node]:
                distance[adj_node] = new_dist

                heapq.heappush(priority_queue, (new_dist, adj_node))

    return distance


V = 6
src = 0

edges = [(0, 1, 2), (0, 4, 1), (1, 2, 3), (4, 2, 2), (4, 5, 4), (2, 3, 6), (5, 3, 1)]

print(dijkstraAlgorithm(V, edges, src))

# TC = O((V+E)log V)
# SC= O(V+E)
