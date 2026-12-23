import heapq

class MedianFinder(object):

    def __init__(self):
        # smaller half: max-heap (store minus values so the biggest comes out first)
        self.smaller_half = []
        # larger half: normal min-heap (smallest comes out first)
        self.larger_half = []

    def addNum(self, num):
        # 1. put it in the smaller half
        heapq.heappush(self.smaller_half, -num)

        # 2. move the biggest of the smaller half across, so every small <= every large
        biggest_small = -heapq.heappop(self.smaller_half)
        heapq.heappush(self.larger_half, biggest_small)

        # 3. keep the smaller half equal in size or one bigger
        larger_half_too_big = (len(self.larger_half) > len(self.smaller_half))
        if larger_half_too_big:
            smallest_large = heapq.heappop(self.larger_half)
            heapq.heappush(self.smaller_half, -smallest_large)

    def findMedian(self):
        odd_count = (len(self.smaller_half) > len(self.larger_half))
        if odd_count:
            return float(-self.smaller_half[0])
        middle_low = -self.smaller_half[0]
        middle_high = self.larger_half[0]
        return (middle_low + middle_high) / 2.0