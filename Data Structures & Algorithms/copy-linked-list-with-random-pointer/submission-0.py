class Solution(object):
    def copyRandomList(self, head):
        # original node -> its copy; None maps to None so empty pointers copy cleanly
        copy_of = {None: None}

        # pass 1: make a lonely copy of every node (no links yet)
        original_node = head
        while original_node is not None:
            copy_of[original_node] = Node(original_node.val)
            original_node = original_node.next

        # pass 2: connect each copy's next and random to the matching copies
        original_node = head
        while original_node is not None:
            node_copy = copy_of[original_node]
            node_copy.next = copy_of[original_node.next]
            node_copy.random = copy_of[original_node.random]
            original_node = original_node.next

        copied_head = copy_of[head]
        return copied_head