import heapq

class Solution(object):
    def networkDelayTime(self, times, n, k):
        # node -> list of (next node, travel time)
        connections_from = {}
        for node in range(1, n + 1):
            connections_from[node] = []
        for source, target, travel_time in times:
            connections_from[source].append((target, travel_time))

        # (time signal arrives, node); smallest time comes out first
        arrivals_to_check = [(0, k)]
        arrival_time_of = {}          # node -> final shortest arrival time

        while len(arrivals_to_check) > 0:
            time_now, node = heapq.heappop(arrivals_to_check)

            # already reached by a faster route
            if node in arrival_time_of:
                continue
            arrival_time_of[node] = time_now

            for next_node, travel_time in connections_from[node]:
                if next_node not in arrival_time_of:
                    heapq.heappush(arrivals_to_check, (time_now + travel_time, next_node))

        every_node_reached = (len(arrival_time_of) == n)
        if not every_node_reached:
            return -1
        # the network is done when the last node gets the signal
        return max(arrival_time_of.values())