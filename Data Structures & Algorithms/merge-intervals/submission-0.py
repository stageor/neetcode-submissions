class Solution(object):
    def merge(self, intervals):
        intervals_by_start = sorted(intervals)

        first_interval = intervals_by_start[0]
        merged_intervals = [[first_interval[0], first_interval[1]]]

        for position in range(1, len(intervals_by_start)):
            current_start = intervals_by_start[position][0]
            current_end = intervals_by_start[position][1]
            last_merged = merged_intervals[-1]

            # touching at one point also counts as overlap
            overlaps_last = (current_start <= last_merged[1])
            if overlaps_last:
                # stretch the last interval if this one reaches further
                last_merged[1] = max(last_merged[1], current_end)
            else:
                merged_intervals.append([current_start, current_end])

        return merged_intervals