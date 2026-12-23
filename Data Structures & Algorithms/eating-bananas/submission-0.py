class Solution(object):
    def minEatingSpeed(self, piles, h):
        slowest_speed = 1
        fastest_speed = max(piles)       # one pile per hour is always fast enough
        best_speed = fastest_speed

        while slowest_speed <= fastest_speed:
            speed_to_try = (slowest_speed + fastest_speed) // 2

            hours_needed = 0
            for pile in piles:
                # hours for this pile = pile / speed, rounded up
                hours_needed += (pile + speed_to_try - 1) // speed_to_try

            finishes_in_time = (hours_needed <= h)
            if finishes_in_time:
                # this speed works; try to find a slower one that also works
                best_speed = speed_to_try
                fastest_speed = speed_to_try - 1
            else:
                # too slow; need a faster speed
                slowest_speed = speed_to_try + 1

        return best_speed