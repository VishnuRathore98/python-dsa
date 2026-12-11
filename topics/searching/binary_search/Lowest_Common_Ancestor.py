class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def lowest_common_ancestor(root, p, q):
    if root is None:
        return None
    if root is p or root is q:
        return root   # found one of the targets

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root   # p and q are on opposite sides -> this is the split point

    return left if left else right   # both in one subtree (or not found)


#         3
#        / \
#       5   1
#      / \ / \
#     6  2 0  8
#       / \
#      7   4
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)
root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

p, q = root.left, root.right                 # 5 and 1
print(lowest_common_ancestor(root, p, q).data)   # 3

p, q = root.left, root.left.right.right      # 5 and 4
print(lowest_common_ancestor(root, p, q).data)   # 5 (a node can be its own ancestor)
