class Solution(object):
    def kthSmallest(self, root, k):
        nodes_waiting = []
        current_node = root
        values_seen_in_order = 0

        while current_node is not None or len(nodes_waiting) > 0:
            # go as far left as possible, remembering the path
            while current_node is not None:
                nodes_waiting.append(current_node)
                current_node = current_node.left

            current_node = nodes_waiting.pop()
            values_seen_in_order += 1

            # inorder gives values smallest first, so the k-th pop is the answer
            reached_kth = (values_seen_in_order == k)
            if reached_kth:
                return current_node.val

            current_node = current_node.right