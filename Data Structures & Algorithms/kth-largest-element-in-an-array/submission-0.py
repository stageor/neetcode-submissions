import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        # min-heap that keeps only the k biggest numbers seen so far
        top_k_numbers = []

        for number in nums:
            heapq.heappush(top_k_numbers, number)
            too_many_kept = (len(top_k_numbers) > k)
            if too_many_kept:
                heapq.heappop(top_k_numbers)     # drop the smallest

        # smallest of the k biggest = the k-th biggest
        kth_largest = top_k_numbers[0]
        return kth_largest