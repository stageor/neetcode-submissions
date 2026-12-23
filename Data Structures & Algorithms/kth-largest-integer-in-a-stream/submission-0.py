import heapq

class KthLargest(object):

    def __init__(self, k, nums):
        self.k = k
        # min-heap holding only the k biggest numbers seen so far
        self.top_k_numbers = []
        for number in nums:
            self.add_and_trim(number)

    def add(self, val):
        self.add_and_trim(val)
        # smallest of the k biggest = the k-th biggest
        kth_largest = self.top_k_numbers[0]
        return kth_largest

    def add_and_trim(self, number):
        heapq.heappush(self.top_k_numbers, number)
        too_many_kept = (len(self.top_k_numbers) > self.k)
        if too_many_kept:
            heapq.heappop(self.top_k_numbers)     # drop the smallest