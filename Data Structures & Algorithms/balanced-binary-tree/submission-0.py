class Solution(object):
    def isBalanced(self, root):
        self.tree_is_balanced = True
        self.height_of(root)
        return self.tree_is_balanced

    def height_of(self, node):
        if node is None:
            return 0

        left_height = self.height_of(node.left)
        right_height = self.height_of(node.right)

        # check this node while we already have both heights
        heights_too_different = (abs(left_height - right_height) > 1)
        if heights_too_different:
            self.tree_is_balanced = False

        node_height = 1 + max(left_height, right_height)
        return node_height