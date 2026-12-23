class Solution(object):
    def mergeKLists(self, lists):
        if len(lists) == 0:
            return None

        lists_left = lists
        # each round pairs lists up and merges each pair, halving the count
        while len(lists_left) > 1:
            merged_this_round = []
            for position in range(0, len(lists_left), 2):
                first_list = lists_left[position]
                has_partner = (position + 1 < len(lists_left))
                second_list = lists_left[position + 1] if has_partner else None
                merged_this_round.append(self.merge_two_lists(first_list, second_list))
            lists_left = merged_this_round

        return lists_left[0]

    def merge_two_lists(self, list1, list2):
        # same as problem 21
        placeholder_node = ListNode(0)
        last_node_of_merged = placeholder_node

        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                last_node_of_merged.next = list1
                list1 = list1.next
            else:
                last_node_of_merged.next = list2
                list2 = list2.next
            last_node_of_merged = last_node_of_merged.next

        if list1 is not None:
            last_node_of_merged.next = list1
        else:
            last_node_of_merged.next = list2

        return placeholder_node.next