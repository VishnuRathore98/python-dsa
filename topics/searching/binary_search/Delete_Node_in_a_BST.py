class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def delete_node(root, key):
    if root is None:
        return None

    if key < root.data:
        root.left = delete_node(root.left, key)
    elif key > root.data:
        root.right = delete_node(root.right, key)
    else:
        # found the node to delete
        if root.left is None:
            return root.right      # case 1 and 2: no left child
        if root.right is None:
            return root.left       # case 2: no right child

        # case 3: two children
        successor = root.right
        while successor.left:
            successor = successor.left       # smallest in right subtree
        root.data = successor.data           # copy its value up
        root.right = delete_node(root.right, successor.data)   # remove the successor

    return root


def inorder(node, result=None):
    if result is None:
        result = []
    if node:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)
    return result


#         5
#        / \
#       3   6
#      / \   \
#     2   4   7
root = TreeNode(5)
root.left = TreeNode(3)
root.right = TreeNode(6)
root.left.left = TreeNode(2)
root.left.right = TreeNode(4)
root.right.right = TreeNode(7)

root = delete_node(root, 3)     # node with two children
print(inorder(root))            # [2, 4, 5, 6, 7]

root = delete_node(root, 6)     # node with one child
print(inorder(root))            # [2, 4, 5, 7]

root = delete_node(root, 2)     # leaf
print(inorder(root))            # [4, 5, 7]
