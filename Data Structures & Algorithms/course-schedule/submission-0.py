from collections import deque

class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        # for each course: which courses it unlocks, and how many prerequisites it still needs
        courses_unlocked_by = []
        for course in range(numCourses):
            courses_unlocked_by.append([])
        prerequisites_still_needed = [0] * numCourses

        for pair in prerequisites:
            course = pair[0]
            required_first = pair[1]
            courses_unlocked_by[required_first].append(course)
            prerequisites_still_needed[course] += 1

        # start with every course that needs nothing
        courses_ready_to_take = deque()
        for course in range(numCourses):
            if prerequisites_still_needed[course] == 0:
                courses_ready_to_take.append(course)

        courses_finished = 0
        while len(courses_ready_to_take) > 0:
            finished_course = courses_ready_to_take.popleft()
            courses_finished += 1

            for next_course in courses_unlocked_by[finished_course]:
                prerequisites_still_needed[next_course] -= 1
                all_prerequisites_done = (prerequisites_still_needed[next_course] == 0)
                if all_prerequisites_done:
                    courses_ready_to_take.append(next_course)

        every_course_finished = (courses_finished == numCourses)
        return every_course_finished