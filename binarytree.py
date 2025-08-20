class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

tree = TreeNode(10)
tree.left = TreeNode(5)
tree.right = TreeNode(15)
tree.left.left = TreeNode(3)
tree.left.right = TreeNode(7)
tree.right.left = TreeNode(12)
tree.right.right = TreeNode(18)

def inorder(Node):
    if Node:
        inorder(Node.left)
        print(Node.val, end="-")
        inorder(Node.right)

def preorder(Node):
    if Node:
        print(Node.val, end="-")
        preorder(Node.left)
        preorder(Node.right)

def postorder(Node):
    if Node:
        postorder(Node.left)
        postorder(Node.right)
        print(Node.val, end="-")

def height(Node):
    if Node is None:
        return -1

    left_height = height(Node.left)
    right_height = height(Node.right)

    return max(left_height, right_height) + 1

def inorder_int(root):
    stack = []
    current = root

    while current or stack:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        print(current.val, end="-")
        current = current.right

def preorder_int(root):
    stack = []
    current = root

    while current or stack:
        while current:
            stack.append(current)
            current = current.left


        print(current.val, end="-")
        current = stack.pop()
        current = current.right

inorder(tree)
print("")
preorder(tree)
print("")
postorder(tree)
print("")
print(height(tree))
print("")
print(inorder_int(tree))
print("")
print(preorder_int(tree))




