class Solution(object):
    def maxDepth(self, root):
        if root is None:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # this node counts as 1, plus the deeper of its two sides
        depth_here = 1 + max(left_depth, right_depth)
        return depth_here