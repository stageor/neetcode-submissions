from collections import deque

class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        courses_unlocked_by = []
        for course in range(numCourses):
            courses_unlocked_by.append([])
        prerequisites_still_needed = [0] * numCourses

        for pair in prerequisites:
            course = pair[0]
            required_first = pair[1]
            courses_unlocked_by[required_first].append(course)
            prerequisites_still_needed[course] += 1

        courses_ready_to_take = deque()
        for course in range(numCourses):
            if prerequisites_still_needed[course] == 0:
                courses_ready_to_take.append(course)

        order_taken = []
        while len(courses_ready_to_take) > 0:
            finished_course = courses_ready_to_take.popleft()
            order_taken.append(finished_course)

            for next_course in courses_unlocked_by[finished_course]:
                prerequisites_still_needed[next_course] -= 1
                all_prerequisites_done = (prerequisites_still_needed[next_course] == 0)
                if all_prerequisites_done:
                    courses_ready_to_take.append(next_course)

        # some courses never became ready, so there is a cycle
        every_course_finished = (len(order_taken) == numCourses)
        if not every_course_finished:
            return []
        return order_taken