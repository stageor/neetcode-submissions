class Solution(object):
    def maxPathSum(self, root):
        # list nodes so that every child comes before its parent (no recursion: tree can be 30,000 deep)
        visit_order = []
        nodes_to_visit = [root]
        while len(nodes_to_visit) > 0:
            node = nodes_to_visit.pop()
            visit_order.append(node)
            if node.left is not None:
                nodes_to_visit.append(node.left)
            if node.right is not None:
                nodes_to_visit.append(node.right)

        # best_going_down[node] = best sum of a path starting at node and going down one side
        best_going_down = {None: 0}
        best_path_sum = float("-inf")

        for node in reversed(visit_order):
            # a negative side only hurts, so treat it as 0 (just don't go that way)
            gain_from_left = max(best_going_down[node.left], 0)
            gain_from_right = max(best_going_down[node.right], 0)

            # path that bends at this node, using both sides
            path_bending_here = node.val + gain_from_left + gain_from_right
            if path_bending_here > best_path_sum:
                best_path_sum = path_bending_here

            # a parent can only continue through ONE side of this node
            best_going_down[node] = node.val + max(gain_from_left, gain_from_right)

        return best_path_sum