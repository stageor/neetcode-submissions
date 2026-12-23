class Solution(object):
    def findItinerary(self, tickets):
        # airport -> destinations, sorted Z to A so pop() gives the alphabetically smallest
        destinations_from = {}
        for source, destination in sorted(tickets, reverse=True):
            if source not in destinations_from:
                destinations_from[source] = []
            destinations_from[source].append(destination)

        current_route = ["JFK"]
        finished_backwards = []

        while len(current_route) > 0:
            current_airport = current_route[-1]
            tickets_left_here = destinations_from.get(current_airport, [])

            if len(tickets_left_here) > 0:
                # use one ticket and fly on
                next_airport = tickets_left_here.pop()
                current_route.append(next_airport)
            else:
                # no way out of here, so its place in the route is fixed
                finished_backwards.append(current_route.pop())

        itinerary = finished_backwards[::-1]
        return itinerary