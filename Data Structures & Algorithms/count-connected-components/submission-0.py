class Solution(object):
    def countComponents(self, n, edges):
        # every node starts alone, as its own group leader
        self.group_leader_of = list(range(n))
        group_count = n

        for edge in edges:
            leader_a = self.find_leader(edge[0])
            leader_b = self.find_leader(edge[1])

            # edge joins two separate groups into one
            groups_are_different = (leader_a != leader_b)
            if groups_are_different:
                self.group_leader_of[leader_b] = leader_a
                group_count -= 1

        return group_count

    def find_leader(self, node):
        while self.group_leader_of[node] != node:
            # shortcut: point to grandparent, so later searches are shorter
            self.group_leader_of[node] = self.group_leader_of[self.group_leader_of[node]]
            node = self.group_leader_of[node]
        return node