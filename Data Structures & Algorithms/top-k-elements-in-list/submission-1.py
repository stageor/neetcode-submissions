class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        times_each_number_appears = {}

        for current_number in nums:
            if current_number in times_each_number_appears:
                times_each_number_appears[current_number] = times_each_number_appears[current_number] + 1
            else:
                times_each_number_appears[current_number] = 1

        # position in this list means how many times number appears
        numbers_by_count = []
        for position in range(len(nums) + 1):
            numbers_by_count.append([])

        for current_number in times_each_number_appears:
            current_count = times_each_number_appears[current_number]
            numbers_by_count[current_count].append(current_number)

        most_frequent_numbers = []

        # start from biggest count, go down to 1
        for current_count in range(len(nums), 0, -1):
            for current_number in numbers_by_count[current_count]:
                most_frequent_numbers.append(current_number)
                if len(most_frequent_numbers) == k:
                    return most_frequent_numbers

        return most_frequent_numbers