# NeetCode gives you this class (do not paste it again if it is already in the editor):
# class Interval(object):
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end

class Solution(object):
    def canAttendMeetings(self, intervals):
        # put meetings in the order they start
        meetings_by_start = sorted(intervals, key=lambda meeting: meeting.start)

        for position in range(1, len(meetings_by_start)):
            previous_meeting = meetings_by_start[position - 1]
            current_meeting = meetings_by_start[position]

            # starts before the previous one has finished -> clash (ending at 8, starting at 8 is fine)
            clashes_with_previous = (current_meeting.start < previous_meeting.end)
            if clashes_with_previous:
                return False

        return True