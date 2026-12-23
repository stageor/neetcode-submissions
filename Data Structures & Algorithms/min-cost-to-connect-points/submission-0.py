class Solution(object):
    def minCostConnectPoints(self, points):
        point_count = len(points)

        # every possible connection: (cost, point a, point b)
        all_connections = []
        for a in range(point_count):
            for b in range(a + 1, point_count):
                cost = abs(points[a][0] - points[b][0]) + abs(points[a][1] - points[b][1])
                all_connections.append((cost, a, b))
        all_connections.sort()

        # union-find: every point starts as its own group leader
        self.group_leader_of = list(range(point_count))

        total_cost = 0
        connections_used = 0
        for cost, a, b in all_connections:
            leader_a = self.find_leader(a)
            leader_b = self.find_leader(b)

            # already connected: this edge would make a loop, skip it
            if leader_a == leader_b:
                continue

            self.group_leader_of[leader_b] = leader_a
            total_cost += cost
            connections_used += 1

            # n points need exactly n - 1 connections
            if connections_used == point_count - 1:
                break

        return total_cost

    def find_leader(self, point):
        while self.group_leader_of[point] != point:
            self.group_leader_of[point] = self.group_leader_of[self.group_leader_of[point]]
            point = self.group_leader_of[point]
        return point