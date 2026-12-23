class Solution(object):
    def mergeTriplets(self, triplets, target):
        found_first_value = False
        found_second_value = False
        found_third_value = False

        for triplet in triplets:
            # max can never go back down, so a value above target ruins the result
            goes_over_target = (triplet[0] > target[0]
                                or triplet[1] > target[1]
                                or triplet[2] > target[2])
            if goes_over_target:
                continue

            # safe triplet: note which target values it supplies
            if triplet[0] == target[0]:
                found_first_value = True
            if triplet[1] == target[1]:
                found_second_value = True
            if triplet[2] == target[2]:
                found_third_value = True

        target_can_be_formed = (found_first_value and found_second_value and found_third_value)
        return target_can_be_formed