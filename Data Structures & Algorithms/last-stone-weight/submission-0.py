import heapq

class Solution(object):
    def lastStoneWeight(self, stones):
        # heapq is a min-heap, so store minus weights to get the heaviest out first
        stones_left = []
        for weight in stones:
            heapq.heappush(stones_left, -weight)

        while len(stones_left) > 1:
            heaviest = -heapq.heappop(stones_left)
            second_heaviest = -heapq.heappop(stones_left)

            # equal stones both vanish; otherwise the leftover piece goes back in
            if heaviest != second_heaviest:
                leftover_piece = heaviest - second_heaviest
                heapq.heappush(stones_left, -leftover_piece)

        if len(stones_left) == 0:
            return 0
        last_stone = -stones_left[0]
        return last_stone