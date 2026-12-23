class Solution(object):
    def validTree(self, n, edges):
        # a tree with n nodes always has exactly n - 1 edges
        if len(edges) != n - 1:
            return False

        # every node starts as its own group leader
        self.group_leader_of = list(range(n))

        for edge in edges:
            leader_a = self.find_leader(edge[0])
            leader_b = self.find_leader(edge[1])

            # already connected, so this edge closes a loop
            edge_makes_loop = (leader_a == leader_b)
            if edge_makes_loop:
                return False

            self.group_leader_of[leader_b] = leader_a

        return True

    def find_leader(self, node):
        while self.group_leader_of[node] != node:
            # shortcut: point to grandparent, so later searches are shorter
            self.group_leader_of[node] = self.group_leader_of[self.group_leader_of[node]]
            node = self.group_leader_of[node]
        return node