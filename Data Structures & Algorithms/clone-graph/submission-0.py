from collections import deque

class Solution(object):
    def cloneGraph(self, node):
        if node is None:
            return None

        # original node -> its copy
        copy_of = {node: Node(node.val)}
        nodes_to_visit = deque([node])

        while len(nodes_to_visit) > 0:
            original_node = nodes_to_visit.popleft()

            for original_neighbor in original_node.neighbors:
                not_copied_yet = (original_neighbor not in copy_of)
                if not_copied_yet:
                    copy_of[original_neighbor] = Node(original_neighbor.val)
                    nodes_to_visit.append(original_neighbor)

                # link copy to copy, never to an original
                copy_of[original_node].neighbors.append(copy_of[original_neighbor])

        copied_start = copy_of[node]
        return copied_start