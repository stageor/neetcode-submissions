class Solution(object):
    def removeNthFromEnd(self, head, n):
        # placeholder in front, so removing the real head works the same way
        placeholder_node = ListNode(0)
        placeholder_node.next = head

        # send the front pointer n nodes ahead
        front_pointer = head
        for step in range(n):
            front_pointer = front_pointer.next

        # move both together; back pointer stays exactly n+1 behind front
        back_pointer = placeholder_node
        while front_pointer is not None:
            front_pointer = front_pointer.next
            back_pointer = back_pointer.next

        # back_pointer is now just before the node to remove; skip over it
        back_pointer.next = back_pointer.next.next

        new_head = placeholder_node.next
        return new_head