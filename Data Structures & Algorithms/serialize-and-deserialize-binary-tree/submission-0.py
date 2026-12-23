from collections import deque

class Codec(object):

    def serialize(self, root):
        # level by level; every empty spot is written as "N" so the shape is kept
        pieces = []
        nodes_to_write = deque([root])
        while len(nodes_to_write) > 0:
            node = nodes_to_write.popleft()
            if node is None:
                pieces.append("N")
                continue
            pieces.append(str(node.val))
            nodes_to_write.append(node.left)
            nodes_to_write.append(node.right)
        return ",".join(pieces)

    def deserialize(self, data):
        values = data.split(",")
        if values[0] == "N":
            return None

        root = TreeNode(int(values[0]))
        nodes_needing_children = deque([root])
        next_value_position = 1

        while len(nodes_needing_children) > 0:
            parent = nodes_needing_children.popleft()

            # next value in the string is this parent's left child
            left_value = values[next_value_position]
            next_value_position += 1
            if left_value != "N":
                parent.left = TreeNode(int(left_value))
                nodes_needing_children.append(parent.left)

            # the one after is its right child
            right_value = values[next_value_position]
            next_value_position += 1
            if right_value != "N":
                parent.right = TreeNode(int(right_value))
                nodes_needing_children.append(parent.right)

        return root