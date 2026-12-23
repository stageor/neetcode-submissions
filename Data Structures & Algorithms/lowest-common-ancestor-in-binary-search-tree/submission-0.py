class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        current_node = root

        while current_node is not None:
            both_smaller = (p.val < current_node.val and q.val < current_node.val)
            both_bigger = (p.val > current_node.val and q.val > current_node.val)

            if both_smaller:
                # both live in the left subtree
                current_node = current_node.left
            elif both_bigger:
                # both live in the right subtree
                current_node = current_node.right
            else:
                # they split here (or one of them is this node): this is the LCA
                return current_node

        return None