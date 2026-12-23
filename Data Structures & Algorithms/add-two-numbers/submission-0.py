class Solution(object):
    def addTwoNumbers(self, l1, l2):
        placeholder_node = ListNode(0)
        last_node_of_result = placeholder_node

        node_from_l1 = l1
        node_from_l2 = l2
        carry = 0

        # keep going while there are digits left or a carry to place
        while node_from_l1 is not None or node_from_l2 is not None or carry > 0:
            digit_from_l1 = 0
            if node_from_l1 is not None:
                digit_from_l1 = node_from_l1.val
                node_from_l1 = node_from_l1.next

            digit_from_l2 = 0
            if node_from_l2 is not None:
                digit_from_l2 = node_from_l2.val
                node_from_l2 = node_from_l2.next

            column_total = digit_from_l1 + digit_from_l2 + carry
            digit_to_write = column_total % 10
            carry = column_total // 10

            last_node_of_result.next = ListNode(digit_to_write)
            last_node_of_result = last_node_of_result.next

        result_head = placeholder_node.next
        return result_head