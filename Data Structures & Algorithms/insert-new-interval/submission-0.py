class Solution(object):
    def insert(self, intervals, newInterval):
        result = []
        position = 0
        total = len(intervals)
        new_start = newInterval[0]
        new_end = newInterval[1]

        # 1. intervals that finish before the new one starts: copy as they are
        while position < total and intervals[position][1] < new_start:
            result.append(intervals[position])
            position += 1

        # 2. intervals that overlap the new one: stretch the new one to cover them
        while position < total and intervals[position][0] <= new_end:
            new_start = min(new_start, intervals[position][0])
            new_end = max(new_end, intervals[position][1])
            position += 1
        result.append([new_start, new_end])

        # 3. intervals that start after the new one ends: copy as they are
        while position < total:
            result.append(intervals[position])
            position += 1

        return result