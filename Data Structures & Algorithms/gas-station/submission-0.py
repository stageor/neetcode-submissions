class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        total_gas = 0
        total_cost = 0
        for station in range(len(gas)):
            total_gas += gas[station]
            total_cost += cost[station]

        # not enough gas in the whole loop -> no start can work
        if total_gas < total_cost:
            return -1

        start_station = 0
        gas_in_tank = 0
        for station in range(len(gas)):
            gas_in_tank += gas[station] - cost[station]

            # ran out before reaching the next station: none of the stations
            # from start_station up to here can be the start; try the next one
            ran_out = (gas_in_tank < 0)
            if ran_out:
                start_station = station + 1
                gas_in_tank = 0

        return start_station