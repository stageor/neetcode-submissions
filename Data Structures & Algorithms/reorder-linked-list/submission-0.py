class Solution(object):
    def reorderList(self, head):
        # step 1: find the middle with slow and fast pointers
        slow_pointer = head
        fast_pointer = head.next
        while fast_pointer is not None and fast_pointer.next is not None:
            slow_pointer = slow_pointer.next
            fast_pointer = fast_pointer.next.next

        # cut the list into two halves
        second_half_head = slow_pointer.next
        slow_pointer.next = None

        # step 2: reverse the second half
        previous_node = None
        current_node = second_half_head
        while current_node is not None:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node
        reversed_second_half = previous_node

        # step 3: weave the halves together, one node from each in turn
        node_from_first = head
        node_from_second = reversed_second_half
        while node_from_second is not None:
            next_in_first = node_from_first.next
            next_in_second = node_from_second.next

            node_from_first.next = node_from_second
            node_from_second.next = next_in_first

            node_from_first = next_in_first
            node_from_second = next_in_second