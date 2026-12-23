import heapq

class Solution(object):
    def minInterval(self, intervals, queries):
        intervals_by_start = sorted(intervals)

        # answer queries from smallest to biggest, but remember where each answer goes
        query_order = sorted(range(len(queries)), key=lambda position: queries[position])

        answers = [-1] * len(queries)
        # (interval length, interval end) for intervals that have already started
        started_intervals = []
        next_interval = 0

        for position in query_order:
            query = queries[position]

            # add every interval that starts at or before this query
            while next_interval < len(intervals_by_start) and intervals_by_start[next_interval][0] <= query:
                left = intervals_by_start[next_interval][0]
                right = intervals_by_start[next_interval][1]
                heapq.heappush(started_intervals, (right - left + 1, right))
                next_interval += 1

            # throw away intervals that already ended before this query
            while len(started_intervals) > 0 and started_intervals[0][1] < query:
                heapq.heappop(started_intervals)

            if len(started_intervals) > 0:
                answers[position] = started_intervals[0][0]

        return answers