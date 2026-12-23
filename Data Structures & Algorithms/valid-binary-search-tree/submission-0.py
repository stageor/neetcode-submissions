class Solution(object):
    def isValidBST(self, root):
        infinity = float("inf")
        # each entry: (node, value must be bigger than this, value must be smaller than this)
        nodes_to_check = [(root, -infinity, infinity)]

        while len(nodes_to_check) > 0:
            current = nodes_to_check.pop()
            node = current[0]
            lower_limit = current[1]
            upper_limit = current[2]

            inside_allowed_range = (lower_limit < node.val < upper_limit)
            if not inside_allowed_range:
                return False

            # left side: must stay below this node
            if node.left is not None:
                nodes_to_check.append((node.left, lower_limit, node.val))
            # right side: must stay above this node
            if node.right is not None:
                nodes_to_check.append((node.right, node.val, upper_limit))

        return True