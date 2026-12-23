class Solution(object):
    def reverseList(self, head):
        previous_node = None
        current_node = head

        while current_node is not None:
            # save the rest of the list before cutting the link
            next_node = current_node.next
            current_node.next = previous_node

            # step both pointers one place forward
            previous_node = current_node
            current_node = next_node

        new_head = previous_node
        return new_head