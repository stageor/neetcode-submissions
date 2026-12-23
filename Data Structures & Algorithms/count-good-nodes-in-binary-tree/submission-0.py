class Solution(object):
    def goodNodes(self, root):
        good_node_count = 0
        # each entry: (node, biggest value on the path from root down to just above it)
        nodes_to_visit = [(root, root.val)]

        while len(nodes_to_visit) > 0:
            current = nodes_to_visit.pop()
            node = current[0]
            biggest_above = current[1]

            node_is_good = (node.val >= biggest_above)
            if node_is_good:
                good_node_count += 1

            biggest_including_this = max(biggest_above, node.val)
            if node.left is not None:
                nodes_to_visit.append((node.left, biggest_including_this))
            if node.right is not None:
                nodes_to_visit.append((node.right, biggest_including_this))

        return good_node_count