class Solution(object):
    def diameterOfBinaryTree(self, root):
        self.longest_path = 0
        self.height_of(root)
        return self.longest_path

    def height_of(self, node):
        if node is None:
            return 0

        left_height = self.height_of(node.left)
        right_height = self.height_of(node.right)

        # longest path that bends at this node: down the left side + down the right side
        path_through_here = left_height + right_height
        if path_through_here > self.longest_path:
            self.longest_path = path_through_here

        node_height = 1 + max(left_height, right_height)
        return node_height