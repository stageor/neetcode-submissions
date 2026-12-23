class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers_already_seen = set()

        for current_number in nums:
            # number came before, so duplicate found
            if current_number in numbers_already_seen:
                return True
            numbers_already_seen.add(current_number)

        # loop finished, nothing repeated
        return False