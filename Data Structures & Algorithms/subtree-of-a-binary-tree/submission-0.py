import sys

class Solution(object):
    def isSubtree(self, root, subRoot):
        sys.setrecursionlimit(10000)   # trees can be 2000 nodes deep

        # visit every node of root; test if the tree starting there equals subRoot
        nodes_to_try = [root]
        while len(nodes_to_try) > 0:
            node = nodes_to_try.pop()
            if self.is_same_tree(node, subRoot):
                return True
            if node.left is not None:
                nodes_to_try.append(node.left)
            if node.right is not None:
                nodes_to_try.append(node.right)
        return False

    def is_same_tree(self, first, second):
        # same as problem 100
        if first is None and second is None:
            return True
        if first is None or second is None:
            return False
        if first.val != second.val:
            return False
        return self.is_same_tree(first.left, second.left) and self.is_same_tree(first.right, second.right)