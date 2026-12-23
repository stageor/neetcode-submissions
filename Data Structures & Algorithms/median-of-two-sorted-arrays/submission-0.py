class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        # binary search on the shorter list, so it stays fast and the other side never goes out of range
        shorter = nums1
        longer = nums2
        if len(shorter) > len(longer):
            shorter = nums2
            longer = nums1

        total_count = len(shorter) + len(longer)
        left_side_size = (total_count + 1) // 2   # left side gets the extra item when total is odd
        infinity = float("inf")

        low = 0
        high = len(shorter)
        while low <= high:
            take_from_shorter = (low + high) // 2
            take_from_longer = left_side_size - take_from_shorter

            # biggest on each left piece and smallest on each right piece (infinity when a piece is empty)
            shorter_left_max = shorter[take_from_shorter - 1] if take_from_shorter > 0 else -infinity
            shorter_right_min = shorter[take_from_shorter] if take_from_shorter < len(shorter) else infinity
            longer_left_max = longer[take_from_longer - 1] if take_from_longer > 0 else -infinity
            longer_right_min = longer[take_from_longer] if take_from_longer < len(longer) else infinity

            split_is_correct = (shorter_left_max <= longer_right_min and longer_left_max <= shorter_right_min)
            if split_is_correct:
                biggest_on_left = max(shorter_left_max, longer_left_max)
                if total_count % 2 == 1:
                    return float(biggest_on_left)
                smallest_on_right = min(shorter_right_min, longer_right_min)
                return (biggest_on_left + smallest_on_right) / 2.0
            elif shorter_left_max > longer_right_min:
                # took too many from shorter
                high = take_from_shorter - 1
            else:
                # took too few from shorter
                low = take_from_shorter + 1