class Solution(object):
    def dailyTemperatures(self, temperatures):
        days_until_warmer = [0] * len(temperatures)
        # positions of days still waiting for a warmer day; their temperatures go down from bottom to top
        days_waiting = []

        for today in range(len(temperatures)):
            today_temperature = temperatures[today]

            # today is the answer for every waiting day that was colder
            while len(days_waiting) > 0 and temperatures[days_waiting[-1]] < today_temperature:
                colder_day = days_waiting.pop()
                days_until_warmer[colder_day] = today - colder_day

            days_waiting.append(today)

        # days still waiting never got a warmer day, so they keep 0
        return days_until_warmer