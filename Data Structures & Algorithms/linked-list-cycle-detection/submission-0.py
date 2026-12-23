class Solution(object):
    def hasCycle(self, head):
        slow_pointer = head
        fast_pointer = head

        # fast moves two steps, so check both of those steps exist
        while fast_pointer is not None and fast_pointer.next is not None:
            slow_pointer = slow_pointer.next
            fast_pointer = fast_pointer.next.next

            pointers_met = (slow_pointer is fast_pointer)
            if pointers_met:
                list_has_cycle = True
                return list_has_cycle

        list_has_cycle = False
        return list_has_cycle