#no deque this time c:
#Time: O(V+E)
#Space: O(V)

class GraphNode:
    def __init__(self, value):
        self.value = value
        self.children = []
        


def bfs(queue, marker = 0):
    if marker < len(queue):
        node = queue[marker]
        print(node.value)
        for i in node.children:
            if i.value not in seen:
                seen.add(i.value)
                queue.append(i)

        bfs(queue,marker+1)


root = GraphNode(0)

node1 = GraphNode(1)
node3 = GraphNode(3)
root.children = [node1, node3]

node2 = GraphNode(2)
node1.children = [node2]

node4 = GraphNode(4)
node5 = GraphNode(5)
node2.children = [node5, node4]
node3.children = [node4, GraphNode(6), GraphNode(7)]

node4.children = [node2, node5]
node5.children = [node4]   



seen = {root.value}
queue = [root]


bfs(queue,0)
