from collections import deque
def ShortestPathInUndirectedGraph(adj,src):
    v = len(adj)
    distance =[-1] *v
    queue = deque()

    queue.append([src,0])
    distance[src]=0

    while queue:
        node,dist= queue.popleft()
        for adj_node in adj[node]:
            if distance[adj_node]==-1:
                distance[adj_node]= dist+1
                queue.append([adj_node,dist+1])
    return distance

adj = [
    [1, 3],       # Node 0
    [0, 2, 4],    # Node 1
    [1, 5],       # Node 2
    [0, 4],       # Node 3
    [1, 3, 5],    # Node 4
    [2, 4]        # Node 5
]

src = 0

print(ShortestPathInUndirectedGraph(adj, src))