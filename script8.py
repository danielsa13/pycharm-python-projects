class Node:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

class Tree:
    def __init__(self,root):
        self.root = Node(root)

    def pre_order(self, start, transversal):
        if start:
            transversal += (str(start.value) + "-")
            transversal = self.pre_order(start.left, transversal)
            transversal = self.pre_order(start.right, transversal)
        return transversal

    def height(self, root, height):
        if root == None:

tree = Tree(1)
tree.root.left = Node(2)
tree.root.right = Node(3)
tree.root.left.left = Node(4)
tree.root.left.right = Node(5)
tree.root.right.left = Node(6)
tree.root.right.right = Node(7)

print(tree.pre_order(tree.root, ""))