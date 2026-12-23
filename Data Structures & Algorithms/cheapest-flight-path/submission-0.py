class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):
        infinity = float("inf")
        cheapest_price_to = [infinity] * n
        cheapest_price_to[src] = 0

        # k stops means at most k + 1 flights, so k + 1 rounds
        for round_number in range(k + 1):
            # copy, so this round only builds on last round's prices
            new_prices = list(cheapest_price_to)

            for flight in flights:
                from_airport = flight[0]
                to_airport = flight[1]
                ticket_price = flight[2]

                from_airport_reachable = (cheapest_price_to[from_airport] != infinity)
                if not from_airport_reachable:
                    continue

                price_using_this_flight = cheapest_price_to[from_airport] + ticket_price
                found_cheaper_way = (price_using_this_flight < new_prices[to_airport])
                if found_cheaper_way:
                    new_prices[to_airport] = price_using_this_flight

            cheapest_price_to = new_prices

        destination_unreachable = (cheapest_price_to[dst] == infinity)
        if destination_unreachable:
            return -1
        return cheapest_price_to[dst]