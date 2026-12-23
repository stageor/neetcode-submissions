from collections import deque

class Solution(object):
    def rightSideView(self, root):
        visible_from_right = []
        if root is None:
            return visible_from_right

        nodes_in_level = deque([root])
        while len(nodes_in_level) > 0:
            level_size = len(nodes_in_level)

            for position_in_level in range(level_size):
                node = nodes_in_level.popleft()

                # the last node of each level is the one you see from the right
                is_last_in_level = (position_in_level == level_size - 1)
                if is_last_in_level:
                    visible_from_right.append(node.val)

                if node.left is not None:
                    nodes_in_level.append(node.left)
                if node.right is not None:
                    nodes_in_level.append(node.right)

        return visible_from_right