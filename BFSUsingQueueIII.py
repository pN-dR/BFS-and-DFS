#Using deque to create an algo in O(V+E) time using collections library
#Time Complexity:O(V+E)
#Space: O(V)


from collections import deque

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


def bfs(graph,source):
    queue = deque()
    queue.append(source)
    seen = {source}
    while queue:
        node = queue.popleft()
        print(node)
        for i in graph[node]:
            if i not in seen:
                seen.add(i)
                queue.append(i)


bfs(graph, 0)
