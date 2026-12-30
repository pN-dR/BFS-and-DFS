# Time:O(V²+E)
# Space: O(V)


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

seen = set()
source = 0
seen.add(source)
queue = [source]

def bfs(queue):
    if queue:
        
        node = queue.pop(0)
        print(node)
        for i in graph[node]:
            if i not in seen:
                seen.add(i)
                queue.append(i)
        bfs(queue)



bfs(queue)
