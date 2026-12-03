class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def invert_tree(root):
    if root is None:
        return None   # base case

    root.left, root.right = root.right, root.left   # swap children

    invert_tree(root.left)
    invert_tree(root.right)
    return root


def inorder(node, result=None):
    if result is None:
        result = []
    if node:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)
    return result


root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.left = TreeNode(6)
root.right.right = TreeNode(9)

print(inorder(root))               # [1, 2, 3, 4, 6, 7, 9]
invert_tree(root)
print(inorder(root))               # [9, 7, 6, 4, 3, 2, 1]
