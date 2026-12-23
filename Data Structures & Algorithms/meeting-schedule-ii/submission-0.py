class Solution(object):
    def minMeetingRooms(self, intervals):
        start_times = sorted([meeting.start for meeting in intervals])
        end_times = sorted([meeting.end for meeting in intervals])

        rooms_in_use = 0
        most_rooms_needed = 0
        next_start = 0
        next_end = 0

        # walk through time; each step is either a meeting starting or one ending
        while next_start < len(start_times):
            meeting_starts_first = (start_times[next_start] < end_times[next_end])
            if meeting_starts_first:
                rooms_in_use += 1
                next_start += 1
            else:
                # a meeting ends first (or at the same moment), freeing its room
                rooms_in_use -= 1
                next_end += 1

            if rooms_in_use > most_rooms_needed:
                most_rooms_needed = rooms_in_use

        return most_rooms_needed