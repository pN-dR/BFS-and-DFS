#Generalised dfs using a class

#Time Complexity:O(V+E)
#Space: O(V)
#for both

def tree():
    class TreeNode:
        def __init__(self, value):
            self.value = value
            self.children = []


    def dfs(root):
        if root is None:
            return []

        stack = [root]
        result = []

        while stack:
            node = stack.pop()

            result.append(node.value)

            for child in reversed(node.children): #doesnt really need to be reversed
                stack.append(child)

        return result


    root = TreeNode(1)

    node2 = TreeNode(2)
    node3 = TreeNode(3)
    node4 = TreeNode(4)

    root.children = [node2, node3, node4]

    node2.children = [TreeNode(5), TreeNode(6)]
    node4.children = [TreeNode(7)]

    print(dfs(root))


def graph():

    class GraphNode:
        def __init__(self, value):
            self.value = value
            self.children = []
           

    def dfs(node):
        print(node.value)
        for i in node.children:
            if i.value not in seen:
                seen.add(i.value)
                dfs(i)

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



    seen = set()
    seen.add(root.value)


    
    dfs(root)


graph()