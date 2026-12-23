class Solution(object):
    def isSameTree(self, p, q):
        both_empty = (p is None and q is None)
        if both_empty:
            return True

        # one empty and the other not: shapes differ
        only_one_empty = (p is None or q is None)
        if only_one_empty:
            return False

        if p.val != q.val:
            return False

        # this pair matches; both left sides and both right sides must match too
        left_sides_match = self.isSameTree(p.left, q.left)
        right_sides_match = self.isSameTree(p.right, q.right)
        trees_are_same = (left_sides_match and right_sides_match)
        return trees_are_same