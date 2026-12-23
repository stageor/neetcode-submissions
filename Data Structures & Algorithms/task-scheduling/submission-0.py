class Solution(object):
    def leastInterval(self, tasks, n):
        # count each task letter
        count_of_task = {}
        for task in tasks:
            count_of_task[task] = count_of_task.get(task, 0) + 1

        # the most common task decides the layout
        highest_count = 0
        for task in count_of_task:
            if count_of_task[task] > highest_count:
                highest_count = count_of_task[task]

        tasks_with_highest_count = 0
        for task in count_of_task:
            if count_of_task[task] == highest_count:
                tasks_with_highest_count += 1

        # frame built around the most common task, gaps filled by others or idle
        cycles_from_frame = (highest_count - 1) * (n + 1) + tasks_with_highest_count

        # if there are enough other tasks to fill every gap, no idle is needed
        least_cycles = max(cycles_from_frame, len(tasks))
        return least_cycles