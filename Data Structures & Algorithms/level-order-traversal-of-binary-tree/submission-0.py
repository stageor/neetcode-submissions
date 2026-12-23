from collections import deque

class Solution(object):
    def levelOrder(self, root):
        all_levels = []
        if root is None:
            return all_levels

        nodes_in_level = deque([root])
        while len(nodes_in_level) > 0:
            level_size = len(nodes_in_level)
            values_in_this_level = []

            # take exactly this level's nodes; their children form the next level
            for count in range(level_size):
                node = nodes_in_level.popleft()
                values_in_this_level.append(node.val)

                if node.left is not None:
                    nodes_in_level.append(node.left)
                if node.right is not None:
                    nodes_in_level.append(node.right)

            all_levels.append(values_in_this_level)

        return all_levels