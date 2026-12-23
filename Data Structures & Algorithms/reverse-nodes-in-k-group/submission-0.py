class Solution(object):
    def reverseKGroup(self, head, k):
        placeholder_node = ListNode(0)
        placeholder_node.next = head
        node_before_group = placeholder_node

        while True:
            # find the k-th node of this group; stop if the group is too short
            last_node_of_group = node_before_group
            for step in range(k):
                last_node_of_group = last_node_of_group.next
                if last_node_of_group is None:
                    return placeholder_node.next

            first_node_after_group = last_node_of_group.next

            # reverse the group; start "previous" at the node after the group,
            # so the reversed group's tail already points onward
            previous_node = first_node_after_group
            current_node = node_before_group.next
            while current_node is not first_node_after_group:
                next_node = current_node.next
                current_node.next = previous_node
                previous_node = current_node
                current_node = next_node

            # old first node is now the group's tail
            old_first_node = node_before_group.next
            node_before_group.next = last_node_of_group
            node_before_group = old_first_node