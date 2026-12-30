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


def dfs_stack():
    source = 0
    seen = set()
    seen.add(source)
    stack = [source]

    while stack:
        print(stack[-1])
        node = stack.pop()
        
        for i in graph[node]:
            if i not in seen:
                seen.add(i)
                stack.append(i)


dfs_stack()