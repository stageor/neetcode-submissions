class Solution(object):
    def mergeTwoLists(self, list1, list2):
        # placeholder node so we never have to special-case the first node
        placeholder_node = ListNode(0)
        last_node_of_merged = placeholder_node

        node_from_list1 = list1
        node_from_list2 = list2

        while node_from_list1 is not None and node_from_list2 is not None:
            list1_value_is_smaller = (node_from_list1.val <= node_from_list2.val)
            if list1_value_is_smaller:
                last_node_of_merged.next = node_from_list1
                node_from_list1 = node_from_list1.next
            else:
                last_node_of_merged.next = node_from_list2
                node_from_list2 = node_from_list2.next
            last_node_of_merged = last_node_of_merged.next

        # one list ran out, so attach whatever is left of the other
        if node_from_list1 is not None:
            last_node_of_merged.next = node_from_list1
        else:
            last_node_of_merged.next = node_from_list2

        merged_head = placeholder_node.next
        return merged_head