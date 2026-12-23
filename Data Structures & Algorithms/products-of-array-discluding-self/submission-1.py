class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_numbers = len(nums)
        final_products = [1] * total_numbers

        # first pass, product of everything on left side
        product_of_left_side = 1
        for position in range(total_numbers):
            final_products[position] = product_of_left_side
            product_of_left_side = product_of_left_side * nums[position]

        # second pass, multiply by everything on right side
        product_of_right_side = 1
        for position in range(total_numbers - 1, -1, -1):
            final_products[position] = final_products[position] * product_of_right_side
            product_of_right_side = product_of_right_side * nums[position]

        return final_products