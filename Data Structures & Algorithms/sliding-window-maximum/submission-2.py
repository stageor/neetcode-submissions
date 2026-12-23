from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # stores positions, biggest number always at front
        useful_positions = deque()
        biggest_in_each_window = []

        for current_position in range(len(nums)):
            current_number = nums[current_position]

            # smaller numbers before this one can never be biggest again
            while useful_positions and nums[useful_positions[-1]] <= current_number:
                useful_positions.pop()

            useful_positions.append(current_position)

            # front position is now outside window
            if useful_positions[0] <= current_position - k:
                useful_positions.popleft()

            # first full window is ready at position k - 1
            if current_position >= k - 1:
                biggest_position = useful_positions[0]
                biggest_in_each_window.append(nums[biggest_position])

        return biggest_in_each_window