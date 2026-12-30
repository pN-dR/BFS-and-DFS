#Making a true O(V+E) time algo without deque
#Time Complexity:O(V+E)
#Space: O(V)

graph = {
    0: [1, 3],
    1: [0, 2],
    2: [1, 4, 5],
    3: [0, 4, 6, 7],
    4: [3, 2, 5],
    5: [4, 2],
    6: [3],
    7: [3]
}
def bfs(graph, source):
    seen = {source}
    queue = [source]
    marker = 0
    while marker < len(queue):
        node = queue[marker]
        print(node)
        for i in graph[node]:
            if i not in seen:
                seen.add(i)
                queue.append(i)
        marker += 1

bfs(graph,0)