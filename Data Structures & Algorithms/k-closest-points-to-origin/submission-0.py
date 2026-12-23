import heapq

class Solution(object):
    def kClosest(self, points, k):
        # heapq is a min-heap; storing minus the distance makes the farthest point sit on top
        closest_so_far = []

        for point in points:
            x = point[0]
            y = point[1]
            squared_distance = x * x + y * y
            heapq.heappush(closest_so_far, (-squared_distance, x, y))

            # more than k kept: throw away the farthest one
            if len(closest_so_far) > k:
                heapq.heappop(closest_so_far)

        result = []
        for entry in closest_so_far:
            result.append([entry[1], entry[2]])
        return result