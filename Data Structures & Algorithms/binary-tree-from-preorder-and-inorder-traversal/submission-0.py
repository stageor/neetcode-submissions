import sys

class Solution(object):
    def buildTree(self, preorder, inorder):
        # a tree of 2001 nodes in one long chain needs deeper recursion than Python's default
        sys.setrecursionlimit(10000)

        self.preorder = preorder
        self.next_root_position = 0

        # value -> where it sits in inorder, for O(1) lookups
        self.position_in_inorder = {}
        for position in range(len(inorder)):
            self.position_in_inorder[inorder[position]] = position

        return self.build_subtree(0, len(inorder) - 1)

    def build_subtree(self, inorder_start, inorder_end):
        no_nodes_in_this_part = (inorder_start > inorder_end)
        if no_nodes_in_this_part:
            return None

        # preorder lists each root before its children, so the next unused value is this root
        root_value = self.preorder[self.next_root_position]
        self.next_root_position += 1
        root = TreeNode(root_value)

        # in inorder, everything left of the root is its left subtree, right of it is the right subtree
        split_position = self.position_in_inorder[root_value]
        root.left = self.build_subtree(inorder_start, split_position - 1)
        root.right = self.build_subtree(split_position + 1, inorder_end)
        return root