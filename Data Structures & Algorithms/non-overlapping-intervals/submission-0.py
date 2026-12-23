class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        # earliest finishing first leaves the most room for the rest
        intervals_by_end = sorted(intervals, key=lambda interval: interval[1])

        intervals_removed = 0
        end_of_last_kept = intervals_by_end[0][1]

        for position in range(1, len(intervals_by_end)):
            start = intervals_by_end[position][0]
            end = intervals_by_end[position][1]

            # touching at one point (start == end of last) is allowed
            overlaps_last_kept = (start < end_of_last_kept)
            if overlaps_last_kept:
                intervals_removed += 1
            else:
                end_of_last_kept = end

        return intervals_removed