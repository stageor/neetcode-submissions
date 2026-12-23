class Solution(object):
    def maxCoins(self, nums):
        # add a 1 on each side so edge balloons have neighbours
        balloons = [1] + nums + [1]
        size = len(balloons)

        # best[left][right] = most coins from bursting every balloon strictly between left and right
        best = []
        for row_number in range(size):
            best.append([0] * size)

        # small gaps first, so the smaller pieces are ready when bigger ones need them
        for gap in range(2, size):
            for left in range(0, size - gap):
                right = left + gap

                # try each balloon in between as the LAST one burst in this range
                for last_burst in range(left + 1, right):
                    coins_for_last = balloons[left] * balloons[last_burst] * balloons[right]
                    coins_left_side = best[left][last_burst]
                    coins_right_side = best[last_burst][right]
                    total_coins = coins_for_last + coins_left_side + coins_right_side

                    if total_coins > best[left][right]:
                        best[left][right] = total_coins

        return best[0][size - 1]