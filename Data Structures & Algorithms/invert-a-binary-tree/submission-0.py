class Solution(object):
    def invertTree(self, root):
        if root is None:
            return None

        # swap this node's two children
        old_left_child = root.left
        root.left = root.right
        root.right = old_left_child

        # then do the same inside each subtree
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root