class Tree():
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

    def breadthfirstsearch(self, root):
        queue = []
        queue.append(root)

        while queue:
            node = queue.pop(0)
            print(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

root = Tree(1)
root.left = Tree(2)
root.right = Tree(3)
root.left.left = Tree(4)
root.left.right = Tree(5)
root.right.left = Tree(6)
root.right.right = Tree(7)

root.breadthfirstsearch(root)
